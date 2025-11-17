import gspread
import os
import json
import re
import time
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
from geopy.exc import GeocoderServiceError


def normalize_address(region, city, address):
    """
    Очищує, розшифровує та стандартизує компоненти адреси для максимальної точності геокодування.
    """
    cleaned_city = re.sub(r'^(с\.|м\.|смт\.)\s*', '', city, flags=re.IGNORECASE).strip()
    cleaned_address = address.replace('\xa0', ' ')

    stop_words = [r'тц\s*вам', r'тц', r'трц', r'ринок', r'\[.*?\]', r'\(.*?\)']
    for word in stop_words:
        cleaned_address = re.sub(word, '', cleaned_address, flags=re.IGNORECASE)

    replacements = {
        r'\bвул\b\.?': 'вулиця', r'\bпросп\b\.?': 'проспект', r'\bпр\b\.?': 'проспект',
        r'\bпл\b\.?': 'площа', r'\bбул\b\.?': 'бульвар',
        r'\bП\.\s*Тичини\b': 'Павла Тичини', r'\bІв\.\s*Франка\b': 'Івана Франка',
        # --- ВИРІШЕННЯ 1: Виправляємо "Рапопорта" ---
        r'\bРапопорта\b': 'Якова Раппапорта',
    }
    for old, new in replacements.items():
        cleaned_address = re.sub(old, new, cleaned_address, flags=re.IGNORECASE)

    if 'вулиця площа' in cleaned_address.lower():
        cleaned_address = cleaned_address.lower().replace('вулиця площа', 'площа')

    if ' - ' in cleaned_address:
        cleaned_address = cleaned_address.split(' - ')[0]

    city_prefix_pattern = r'^(м\.\s*)?{}\s*[,]?\s*'.format(re.escape(cleaned_city))
    cleaned_address = re.sub(city_prefix_pattern, '', cleaned_address, flags=re.IGNORECASE).strip()

    cleaned_address = cleaned_address.strip(' .,\t\n\r')

    full_address_str = f"Україна, {region} область, {cleaned_city}, {cleaned_address}"
    simple_address_str = f"Україна, {cleaned_city}, {cleaned_address}"

    return full_address_str, simple_address_str


def get_locations_from_sheet():
    """
    Підключається до Google Sheets, геокодує адреси через Nominatim
    та повертає список відкритих локацій з координатами.
    """
    try:
        geolocator = Nominatim(user_agent="vape_brothers_store_locator_app/1.4")  # Оновив версію
        geocode = RateLimiter(geolocator.geocode, min_delay_seconds=1.1, error_wait_seconds=5.0)

        creds_json_str = os.getenv("GOOGLE_CREDENTIALS_JSON")
        if not creds_json_str: raise ValueError("Змінна середовища GOOGLE_CREDENTIALS_JSON не встановлена.")
        creds_dict = json.loads(creds_json_str)
        gc = gspread.service_account_from_dict(creds_dict)
        spreadsheet_url = "https://docs.google.com/spreadsheets/d/1TjaTwJTrOBLE9xBJtrVtKKNBCnb5mauK4-s0X1zU8zE"
        worksheet = gc.open_by_url(spreadsheet_url).sheet1
        all_values = worksheet.get_all_values()
        data_rows = all_values[1:]

        open_locations = []
        current_region, current_city = "", ""

        print("Запуск синхронізації локацій з Google Sheets...")

        for row in data_rows:
            if len(row) < 7: continue

            region_val, city_val, address_val = row[1].strip(), row[2].strip(), row[3].strip()
            work_hours_f, work_hours_g = row[5].strip().upper(), row[6].strip().upper()

            if region_val == 'ОБЛАСТЬ' or not address_val or 'ЗАЧИНЕНО' in work_hours_f or 'ЗАЧИНЕНО' in work_hours_g:
                continue

            if region_val: current_region = region_val
            if city_val: current_city = city_val
            if not current_city: continue

            full_address, simple_address = normalize_address(current_region, current_city, address_val)
            location = None

            try:
                location = geocode(full_address)

                if not location:
                    time.sleep(1)
                    location = geocode(simple_address)

                if not location:
                    time.sleep(1)
                    address_no_number = re.sub(r'[,]?\s*\d+.*$', '', full_address).strip()
                    print(f"  -> Не вдалося знайти '{full_address}'. Спроба без номера будинку: '{address_no_number}'")
                    location = geocode(address_no_number)

                if location:
                    print(f"Адресу '{address_val}' успішно геокодовано -> {full_address}")
                else:
                    print(f"ПОПЕРЕДЖЕННЯ: Не вдалося знайти координати для '{address_val}' після всіх спроб.")

            except GeocoderServiceError as e:
                print(f"ПОМИЛКА СЕРВЕРА для '{full_address}': {e}.")

            lat, lng = (location.latitude, location.longitude) if location else (None, None)

            location_data = {
                "region": current_region.replace('ОБЛАСТЬ', '').strip().capitalize(),
                "city": re.sub(r'^(с\.|м\.|смт\.)\s*', '', current_city, flags=re.IGNORECASE).strip(),
                "address": address_val, "latitude": lat, "longitude": lng
            }
            open_locations.append(location_data)

        print(f"\nЗнайдено та оброблено {len(open_locations)} відкритих локацій.")
        return open_locations

    except Exception as e:
        print(f"СТАЛАСЯ КРИТИЧНА ПОМИЛКА: {e}")
        return []
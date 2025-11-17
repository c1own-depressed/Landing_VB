<template>
  <Transition name="page-fade" mode="out-in" appear>
    <div class="store-locator-wrapper">
      <div class="store-locator-container">

        <div class="left-column">
          <h1 ref="mainTitle">ЛОКАЦІЇ НАШИХ МАГАЗИНІВ</h1>
          <div class="region-filters">
            <button
                v-for="region in regions"
                :key="region"
                @click="selectRegion(region)"
                :class="{ active: activeRegion === region }"
            >
              {{ region }}
            </button>
          </div>
        </div>

        <div class="right-column">
          <l-map
              ref="map"
              class="leaflet-map"
              :zoom="mapZoom"
              :center="mapCenter"
              @ready="onMapReady"
          >
            <l-tile-layer
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                layer-type="base"
                name="OpenStreetMap"
            ></l-tile-layer>

            <l-marker
                v-for="location in filteredLocations"
                :key="location.id"
                :lat-lng="[location.latitude, location.longitude]"
            >
              <l-popup>
                <div class="info-window">
                  <strong>{{ location.city }}</strong><br/>
                  {{ location.address }}
                </div>
              </l-popup>
            </l-marker>
          </l-map>
        </div>

      </div>
    </div>
  </Transition>
</template>

<script setup>
import { ref, computed, onMounted, nextTick } from 'vue';
import axios from 'axios';
import "leaflet/dist/leaflet.css";
import { LMap, LTileLayer, LMarker, LPopup } from "@vue-leaflet/vue-leaflet";
import { Icon } from 'leaflet';

import markerIcon from 'leaflet/dist/images/marker-icon.png';
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png';
import markerShadow from 'leaflet/dist/images/marker-shadow.png';
delete Icon.Default.prototype._getIconUrl;
Icon.Default.mergeOptions({
  iconUrl: markerIcon,
  iconRetinaUrl: markerIcon2x,
  shadowUrl: markerShadow,
});

const allLocations = ref([]);
const regions = ref([]);
const activeRegion = ref('Всі області');
const mapCenter = ref([48.3794, 31.1656]);
const mapZoom = ref(6);
let mapInstance = null;
const mainTitle = ref(null);

const regionCenters = {
  'Всі області':      { center: [48.3794, 31.1656], zoom: 6 },
  'Львівська':        { center: [49.8397, 24.0297], zoom: 8 },
  'Івано-франківська':{ center: [48.9226, 24.7111], zoom: 8 },
  'Київська':         { center: [50.4501, 30.5234], zoom: 9 },
  'Житомирська':      { center: [50.2547, 28.6587], zoom: 7 },
  'Рівненська':       { center: [50.6199, 26.2516], zoom: 9 },
  'Черкаська':        { center: [49.4444, 32.0598], zoom: 9 },
  'Кіровоградська':   { center: [48.5079, 32.2623], zoom: 9 },
};

const filteredLocations = computed(() => {
  const locationsWithCoords = allLocations.value.filter(loc => loc.latitude && loc.longitude);
  if (activeRegion.value === 'Всі області') {
    return locationsWithCoords;
  }
  return locationsWithCoords.filter(loc => loc.region === activeRegion.value);
});

const onMapReady = (leafletObject) => {
  mapInstance = leafletObject;
  setTimeout(() => {
    leafletObject.invalidateSize();
  }, 400);
};

const selectRegion = (regionName) => {
  activeRegion.value = regionName;
  const newView = regionCenters[regionName] || regionCenters['Всі області'];
  if (mapInstance) {
    mapInstance.flyTo(newView.center, newView.zoom);
  }
};

onMounted(async () => {
  if (mainTitle.value) {
    const originalText = mainTitle.value.innerHTML;
    const correctedText = originalText.replace(/Ї/g, '\u00CF');
    mainTitle.value.innerHTML = correctedText;
  }

  try {
    const response = await axios.get('http://localhost:8000/locations');
    allLocations.value = response.data;
    const uniqueRegions = new Set(response.data.map(loc => loc.region).filter(Boolean));
    regions.value = ['Всі області', ...Array.from(uniqueRegions)];
  } catch (error) {
    console.error("Не вдалося завантажити локації:", error);
  }
});
</script>

<style scoped>
.store-locator-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  padding: 64px 40px;
  background-color: #fff;
  color: #000;
}

.store-locator-container {
  display: flex;
  max-width: 1440px;
  margin: 0 auto;
  gap: 114px;
}

.left-column {
  width: 381px;
  flex-shrink: 0;
}

.right-column {
  flex-grow: 1;
  position: relative;
}

.leaflet-map {
  height: 520px;
  width: 100%;
  border-radius: 16px;
  position: relative;
  z-index: 10;
}

h1 {
  font-weight: 500;
  font-size: 32px;
  line-height: 42px;
  text-transform: uppercase;
  margin: 0 0 36px 0;
}

.region-filters {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 8px;
}

.region-filters button {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  font-weight: 500;
  font-size: 24px;
  line-height: 36px;
  background: none;
  border: none;
  cursor: pointer;
  padding: 0;
  color: #888888;
  transition: color 0.3s ease;
}

.region-filters button.active {
  color: #000000;
}

.info-window {
  padding: 5px;
  font-size: 16px;
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
}

:deep(.leaflet-pane) {
  z-index: 2 !important;
}

:deep(.leaflet-control) {
  z-index: 3 !important;
}

@media (max-width: 767.98px) {
  .store-locator-wrapper {
    padding-top: 89px;
    padding-left: 0;
    padding-right: 0;
    padding-bottom: 0;
  }
  .store-locator-container {
    flex-direction: column-reverse;
    gap: 40px;
  }
  .left-column {
    width: 100%;
    padding: 0 20px 24px 20px;
  }
  .right-column {
    width: 100%;
    height: 248px;
  }
  .leaflet-map {
    height: 100%;
    border-radius: 0 0 12px 12px;
  }
  h1 {
    font-size: 24px;
    line-height: 27px;
    margin: 0 0 20px 0;
  }
  .region-filters {
    flex-direction: row;
    flex-wrap: wrap;
    gap: 10px 30px;
  }
  .region-filters button {
    font-size: 20px;
    line-height: 36px;
  }
}

@media (min-width: 768px) and (max-width: 1023.98px) {
  .store-locator-wrapper {
    padding-top: 104px;
    padding-left: 0;
    padding-right: 0;
    padding-bottom: 0;
  }
  .store-locator-container {
    flex-direction: column-reverse;
    gap: 40px;
  }
  .left-column {
    width: 100%;
    padding: 0 24px 24px 24px;
  }
  .right-column {
    width: 100%;
    height: 387px;
  }
  .leaflet-map {
    height: 100%;
    border-radius: 0 0 16px 16px;
  }
  h1 {
    font-size: 32px;
    line-height: 42px;
    margin: 0 0 36px 0;
  }
  .region-filters {
    flex-direction: row;
    flex-wrap: wrap;
    gap: 16px;
  }
  .region-filters button {
    font-size: 24px;
    line-height: 36px;
  }
}

.page-fade-enter-active {
  transition: opacity 0.4s ease-out;
}

.page-fade-enter-from {
  opacity: 0;
}

.page-fade-leave-active {
  transition: opacity 0.3s ease-in;
}
.page-fade-leave-to {
  opacity: 0;
}
</style>
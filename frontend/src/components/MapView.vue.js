import { onBeforeUnmount, onMounted, watch } from 'vue';
import L from 'leaflet';
const props = defineProps();
const emit = defineEmits();
let map = null;
let markers = L.layerGroup();
function colorFor(risk) {
    return risk === '高' ? '#c83d2d' : risk === '中' ? '#d78f18' : '#2a7358';
}
function refreshMarkers() {
    if (!map)
        return;
    markers.clearLayers();
    props.events.forEach((event) => {
        const marker = L.circleMarker([event.latitude, event.longitude], {
            radius: event.id === props.selectedId ? 11 : 8,
            color: '#ffffff',
            weight: 2,
            fillColor: colorFor(event.risk_level),
            fillOpacity: 1,
        });
        marker.bindTooltip(`${event.location_name} · ${event.risk_level}风险`, { direction: 'top' });
        marker.on('click', () => emit('select', event));
        markers.addLayer(marker);
    });
}
watch(() => [props.events, props.selectedId], refreshMarkers, { deep: true });
onMounted(() => {
    map = L.map('event-map', { zoomControl: false }).setView([26.0745, 119.2965], 6);
    L.control.zoom({ position: 'bottomright' }).addTo(map);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; OpenStreetMap contributors',
    }).addTo(map);
    markers.addTo(map);
    refreshMarkers();
});
watch(() => props.selectedId, (id) => {
    const event = props.events.find((item) => item.id === id);
    if (event && map)
        map.flyTo([event.latitude, event.longitude], 10, { duration: 0.65 });
});
onBeforeUnmount(() => map?.remove()); /* PartiallyEnd: #3632/scriptSetup.vue */
function __VLS_template() {
    const __VLS_ctx = {};
    let __VLS_components;
    let __VLS_directives;
    __VLS_elementAsFunction(__VLS_intrinsicElements.section, __VLS_intrinsicElements.section)({
        ...{ class: ("map-surface") },
        'aria-label': ("林火事件地图"),
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("surface-heading") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
        ...{ class: ("section-label") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.h2, __VLS_intrinsicElements.h2)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("legend") },
        'aria-label': ("风险图例"),
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.i, __VLS_intrinsicElements.i)({
        ...{ class: ("dot danger") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.i, __VLS_intrinsicElements.i)({
        ...{ class: ("dot warning") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.i, __VLS_intrinsicElements.i)({
        ...{ class: ("dot normal") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        id: ("event-map"),
        ...{ class: ("map-canvas") },
    });
    ['map-surface', 'surface-heading', 'section-label', 'legend', 'dot', 'danger', 'dot', 'warning', 'dot', 'normal', 'map-canvas',];
    var __VLS_slots;
    var $slots;
    let __VLS_inheritedAttrs;
    var $attrs;
    const __VLS_refs = {};
    var $refs;
    var $el;
    return {
        attrs: {},
        slots: __VLS_slots,
        refs: $refs,
        rootEl: $el,
    };
}
;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {};
    },
    __typeEmits: {},
    __typeProps: {},
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
    __typeEmits: {},
    __typeProps: {},
    __typeEl: {},
});
; /* PartiallyEnd: #4569/main.vue */

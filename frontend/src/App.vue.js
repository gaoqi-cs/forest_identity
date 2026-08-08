import { computed, ref } from 'vue';
import { Download, Flame, RefreshCw, ShieldCheck } from 'lucide-vue-next';
import EventDetail from './components/EventDetail.vue';
import MapView from './components/MapView.vue';
import UploadAnalysis from './components/UploadAnalysis.vue';
const events = ref([]);
const stats = ref(null);
const selectedId = ref(null);
const busy = ref(false);
const loadError = ref('');
const selectedEvent = computed(() => events.value.find((item) => item.id === selectedId.value) ?? null);
async function loadData() {
    busy.value = true;
    loadError.value = '';
    try {
        const [eventsResponse, statsResponse] = await Promise.all([fetch('/api/v1/events'), fetch('/api/v1/stats')]);
        if (!eventsResponse.ok || !statsResponse.ok)
            throw new Error('服务暂不可用');
        const list = await eventsResponse.json();
        events.value = list.items;
        stats.value = await statsResponse.json();
        if (!selectedId.value && events.value[0])
            selectedId.value = events.value[0].id;
    }
    catch (reason) {
        loadError.value = reason instanceof Error ? reason.message : '服务暂不可用';
    }
    finally {
        busy.value = false;
    }
}
function onAnalysis(event) {
    events.value.unshift(event);
    selectedId.value = event.id;
    loadData();
}
async function updateStatus(status) {
    if (!selectedEvent.value)
        return;
    const response = await fetch(`/api/v1/events/${selectedEvent.value.id}/status`, {
        method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ status }),
    });
    if (response.ok) {
        const updated = await response.json();
        events.value = events.value.map((item) => item.id === updated.id ? updated : item);
        loadData();
    }
}
; /* PartiallyEnd: #3632/scriptSetup.vue */
function __VLS_template() {
    const __VLS_ctx = {};
    let __VLS_components;
    let __VLS_directives;
    __VLS_elementAsFunction(__VLS_intrinsicElements.main, __VLS_intrinsicElements.main)({
        ...{ class: ("app-shell") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.header, __VLS_intrinsicElements.header)({
        ...{ class: ("command-bar") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("brand-lockup") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ class: ("brand-mark") },
    });
    const __VLS_0 = {}.Flame;
    /** @type { [typeof __VLS_components.Flame, ] } */ ;
    // @ts-ignore
    const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
        size: ((22)),
    }));
    const __VLS_2 = __VLS_1({
        size: ((22)),
    }, ...__VLS_functionalComponentArgsRest(__VLS_1));
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.h1, __VLS_intrinsicElements.h1)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("system-status") },
    });
    const __VLS_6 = {}.ShieldCheck;
    /** @type { [typeof __VLS_components.ShieldCheck, ] } */ ;
    // @ts-ignore
    const __VLS_7 = __VLS_asFunctionalComponent(__VLS_6, new __VLS_6({
        size: ((17)),
    }));
    const __VLS_8 = __VLS_7({
        size: ((17)),
    }, ...__VLS_functionalComponentArgsRest(__VLS_7));
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
    (__VLS_ctx.stats?.detector_mode ?? '正在连接识别服务');
    __VLS_elementAsFunction(__VLS_intrinsicElements.i, __VLS_intrinsicElements.i)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("header-actions") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.button, __VLS_intrinsicElements.button)({
        ...{ onClick: (__VLS_ctx.loadData) },
        ...{ class: ("icon-button") },
        type: ("button"),
        title: ("刷新事件"),
        disabled: ((__VLS_ctx.busy)),
    });
    const __VLS_12 = {}.RefreshCw;
    /** @type { [typeof __VLS_components.RefreshCw, ] } */ ;
    // @ts-ignore
    const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
        ...{ class: (({ spin: __VLS_ctx.busy })) },
        size: ((18)),
    }));
    const __VLS_14 = __VLS_13({
        ...{ class: (({ spin: __VLS_ctx.busy })) },
        size: ((18)),
    }, ...__VLS_functionalComponentArgsRest(__VLS_13));
    __VLS_elementAsFunction(__VLS_intrinsicElements.a, __VLS_intrinsicElements.a)({
        ...{ class: ("export-button") },
        href: ("/api/v1/events.csv"),
    });
    const __VLS_18 = {}.Download;
    /** @type { [typeof __VLS_components.Download, ] } */ ;
    // @ts-ignore
    const __VLS_19 = __VLS_asFunctionalComponent(__VLS_18, new __VLS_18({
        size: ((17)),
    }));
    const __VLS_20 = __VLS_19({
        size: ((17)),
    }, ...__VLS_functionalComponentArgsRest(__VLS_19));
    if (__VLS_ctx.stats) {
        __VLS_elementAsFunction(__VLS_intrinsicElements.section, __VLS_intrinsicElements.section)({
            ...{ class: ("status-strip") },
            'aria-label': ("系统统计"),
        });
        __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.b, __VLS_intrinsicElements.b)({});
        (__VLS_ctx.stats.total);
        __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.b, __VLS_intrinsicElements.b)({});
        (__VLS_ctx.stats.pending);
        __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.b, __VLS_intrinsicElements.b)({});
        (__VLS_ctx.stats.high_risk);
        __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.b, __VLS_intrinsicElements.b)({});
        (__VLS_ctx.stats.confirmed);
        __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ class: ("latest") },
        });
        (__VLS_ctx.stats.latest_at ? new Date(__VLS_ctx.stats.latest_at).toLocaleString('zh-CN') : '暂无事件');
    }
    if (__VLS_ctx.loadError) {
        __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
            ...{ class: ("load-error") },
            role: ("alert"),
        });
        (__VLS_ctx.loadError);
    }
    __VLS_elementAsFunction(__VLS_intrinsicElements.section, __VLS_intrinsicElements.section)({
        ...{ class: ("workbench") },
    });
    // @ts-ignore
    /** @type { [typeof UploadAnalysis, ] } */ ;
    // @ts-ignore
    const __VLS_24 = __VLS_asFunctionalComponent(UploadAnalysis, new UploadAnalysis({
        ...{ 'onComplete': {} },
    }));
    const __VLS_25 = __VLS_24({
        ...{ 'onComplete': {} },
    }, ...__VLS_functionalComponentArgsRest(__VLS_24));
    let __VLS_29;
    const __VLS_30 = {
        onComplete: (__VLS_ctx.onAnalysis)
    };
    let __VLS_26;
    let __VLS_27;
    var __VLS_28;
    // @ts-ignore
    /** @type { [typeof MapView, ] } */ ;
    // @ts-ignore
    const __VLS_31 = __VLS_asFunctionalComponent(MapView, new MapView({
        ...{ 'onSelect': {} },
        events: ((__VLS_ctx.events)),
        selectedId: ((__VLS_ctx.selectedId)),
    }));
    const __VLS_32 = __VLS_31({
        ...{ 'onSelect': {} },
        events: ((__VLS_ctx.events)),
        selectedId: ((__VLS_ctx.selectedId)),
    }, ...__VLS_functionalComponentArgsRest(__VLS_31));
    let __VLS_36;
    const __VLS_37 = {
        onSelect: (...[$event]) => {
            __VLS_ctx.selectedId = $event.id;
        }
    };
    let __VLS_33;
    let __VLS_34;
    var __VLS_35;
    // @ts-ignore
    /** @type { [typeof EventDetail, ] } */ ;
    // @ts-ignore
    const __VLS_38 = __VLS_asFunctionalComponent(EventDetail, new EventDetail({
        ...{ 'onStatus': {} },
        event: ((__VLS_ctx.selectedEvent)),
    }));
    const __VLS_39 = __VLS_38({
        ...{ 'onStatus': {} },
        event: ((__VLS_ctx.selectedEvent)),
    }, ...__VLS_functionalComponentArgsRest(__VLS_38));
    let __VLS_43;
    const __VLS_44 = {
        onStatus: (__VLS_ctx.updateStatus)
    };
    let __VLS_40;
    let __VLS_41;
    var __VLS_42;
    __VLS_elementAsFunction(__VLS_intrinsicElements.section, __VLS_intrinsicElements.section)({
        ...{ class: ("event-ledger") },
        'aria-labelledby': ("ledger-title"),
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("surface-heading") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
        ...{ class: ("section-label") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.h2, __VLS_intrinsicElements.h2)({
        id: ("ledger-title"),
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
    (__VLS_ctx.events.length);
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("table-wrap") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.table, __VLS_intrinsicElements.table)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.thead, __VLS_intrinsicElements.thead)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.tr, __VLS_intrinsicElements.tr)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.th, __VLS_intrinsicElements.th)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.th, __VLS_intrinsicElements.th)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.th, __VLS_intrinsicElements.th)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.th, __VLS_intrinsicElements.th)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.th, __VLS_intrinsicElements.th)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.th, __VLS_intrinsicElements.th)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.th, __VLS_intrinsicElements.th)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.tbody, __VLS_intrinsicElements.tbody)({});
    for (const [event] of __VLS_getVForSourceType((__VLS_ctx.events))) {
        __VLS_elementAsFunction(__VLS_intrinsicElements.tr, __VLS_intrinsicElements.tr)({
            ...{ onClick: (...[$event]) => {
                    __VLS_ctx.selectedId = event.id;
                } },
            ...{ onKeydown: (...[$event]) => {
                    __VLS_ctx.selectedId = event.id;
                } },
            key: ((event.id)),
            ...{ class: (({ selected: __VLS_ctx.selectedId === event.id })) },
            tabindex: ("0"),
        });
        __VLS_elementAsFunction(__VLS_intrinsicElements.td, __VLS_intrinsicElements.td)({});
        (new Date(event.created_at).toLocaleString('zh-CN'));
        __VLS_elementAsFunction(__VLS_intrinsicElements.td, __VLS_intrinsicElements.td)({});
        (event.location_name);
        __VLS_elementAsFunction(__VLS_intrinsicElements.td, __VLS_intrinsicElements.td)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ class: ("risk-badge") },
            ...{ class: ((`risk-${event.risk_level}`)) },
        });
        (event.risk_level);
        __VLS_elementAsFunction(__VLS_intrinsicElements.td, __VLS_intrinsicElements.td)({});
        (Math.round(event.confidence * 100));
        __VLS_elementAsFunction(__VLS_intrinsicElements.td, __VLS_intrinsicElements.td)({});
        (event.fire_regions);
        (event.smoke_regions);
        __VLS_elementAsFunction(__VLS_intrinsicElements.td, __VLS_intrinsicElements.td)({});
        (event.status);
        __VLS_elementAsFunction(__VLS_intrinsicElements.td, __VLS_intrinsicElements.td)({});
        (event.latitude.toFixed(4));
        (event.longitude.toFixed(4));
    }
    if (!__VLS_ctx.events.length) {
        __VLS_elementAsFunction(__VLS_intrinsicElements.tr, __VLS_intrinsicElements.tr)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.td, __VLS_intrinsicElements.td)({
            colspan: ("7"),
            ...{ class: ("empty-row") },
        });
    }
    ['app-shell', 'command-bar', 'brand-lockup', 'brand-mark', 'system-status', 'header-actions', 'icon-button', 'spin', 'export-button', 'status-strip', 'latest', 'load-error', 'workbench', 'event-ledger', 'surface-heading', 'section-label', 'table-wrap', 'selected', 'risk-badge', 'empty-row',];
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
        return {
            Download: Download,
            Flame: Flame,
            RefreshCw: RefreshCw,
            ShieldCheck: ShieldCheck,
            EventDetail: EventDetail,
            MapView: MapView,
            UploadAnalysis: UploadAnalysis,
            events: events,
            stats: stats,
            selectedId: selectedId,
            busy: busy,
            loadError: loadError,
            selectedEvent: selectedEvent,
            loadData: loadData,
            onAnalysis: onAnalysis,
            updateStatus: updateStatus,
        };
    },
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
});
; /* PartiallyEnd: #4569/main.vue */

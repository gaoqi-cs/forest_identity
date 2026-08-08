import { computed } from 'vue';
import { CheckCircle2, CircleX, Flame, ScanSearch, Wind } from 'lucide-vue-next';
const props = defineProps();
const emit = defineEmits();
const apiOrigin = window.location.port === '5173' ? 'http://127.0.0.1:8000' : '';
const imageUrl = computed(() => props.event ? `${apiOrigin}${props.event.annotated_url}` : ''); /* PartiallyEnd: #3632/scriptSetup.vue */
function __VLS_template() {
    const __VLS_ctx = {};
    let __VLS_components;
    let __VLS_directives;
    __VLS_elementAsFunction(__VLS_intrinsicElements.section, __VLS_intrinsicElements.section)({
        ...{ class: ("detail-panel") },
        'aria-label': ("识别结果详情"),
    });
    if (__VLS_ctx.event) {
        __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
            ...{ class: ("detail-title") },
        });
        __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
            ...{ class: ("section-label") },
        });
        (__VLS_ctx.event.id);
        __VLS_elementAsFunction(__VLS_intrinsicElements.h2, __VLS_intrinsicElements.h2)({});
        (__VLS_ctx.event.location_name);
        __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
            ...{ class: ("risk-badge") },
            ...{ class: ((`risk-${__VLS_ctx.event.risk_level}`)) },
        });
        (__VLS_ctx.event.risk_level);
        __VLS_elementAsFunction(__VLS_intrinsicElements.img)({
            ...{ class: ("analysis-image") },
            src: ((__VLS_ctx.imageUrl)),
            alt: ("带检测框的林火识别结果"),
        });
        __VLS_elementAsFunction(__VLS_intrinsicElements.dl, __VLS_intrinsicElements.dl)({
            ...{ class: ("evidence-grid") },
        });
        __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.dt, __VLS_intrinsicElements.dt)({});
        const __VLS_0 = {}.Flame;
        /** @type { [typeof __VLS_components.Flame, ] } */ ;
        // @ts-ignore
        const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
            size: ((15)),
        }));
        const __VLS_2 = __VLS_1({
            size: ((15)),
        }, ...__VLS_functionalComponentArgsRest(__VLS_1));
        __VLS_elementAsFunction(__VLS_intrinsicElements.dd, __VLS_intrinsicElements.dd)({});
        (__VLS_ctx.event.fire_regions);
        __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.dt, __VLS_intrinsicElements.dt)({});
        const __VLS_6 = {}.Wind;
        /** @type { [typeof __VLS_components.Wind, ] } */ ;
        // @ts-ignore
        const __VLS_7 = __VLS_asFunctionalComponent(__VLS_6, new __VLS_6({
            size: ((15)),
        }));
        const __VLS_8 = __VLS_7({
            size: ((15)),
        }, ...__VLS_functionalComponentArgsRest(__VLS_7));
        __VLS_elementAsFunction(__VLS_intrinsicElements.dd, __VLS_intrinsicElements.dd)({});
        (__VLS_ctx.event.smoke_regions);
        __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.dt, __VLS_intrinsicElements.dt)({});
        const __VLS_12 = {}.ScanSearch;
        /** @type { [typeof __VLS_components.ScanSearch, ] } */ ;
        // @ts-ignore
        const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
            size: ((15)),
        }));
        const __VLS_14 = __VLS_13({
            size: ((15)),
        }, ...__VLS_functionalComponentArgsRest(__VLS_13));
        __VLS_elementAsFunction(__VLS_intrinsicElements.dd, __VLS_intrinsicElements.dd)({});
        (Math.round(__VLS_ctx.event.confidence * 100));
        __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.dt, __VLS_intrinsicElements.dt)({});
        __VLS_elementAsFunction(__VLS_intrinsicElements.dd, __VLS_intrinsicElements.dd)({});
        (__VLS_ctx.event.detector);
        __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
            ...{ class: ("status-actions") },
        });
        __VLS_elementAsFunction(__VLS_intrinsicElements.button, __VLS_intrinsicElements.button)({
            ...{ onClick: (...[$event]) => {
                    if (!((__VLS_ctx.event)))
                        return;
                    __VLS_ctx.emit('status', '已确认');
                } },
            type: ("button"),
            ...{ class: ("confirm") },
        });
        const __VLS_18 = {}.CheckCircle2;
        /** @type { [typeof __VLS_components.CheckCircle2, ] } */ ;
        // @ts-ignore
        const __VLS_19 = __VLS_asFunctionalComponent(__VLS_18, new __VLS_18({
            size: ((17)),
        }));
        const __VLS_20 = __VLS_19({
            size: ((17)),
        }, ...__VLS_functionalComponentArgsRest(__VLS_19));
        __VLS_elementAsFunction(__VLS_intrinsicElements.button, __VLS_intrinsicElements.button)({
            ...{ onClick: (...[$event]) => {
                    if (!((__VLS_ctx.event)))
                        return;
                    __VLS_ctx.emit('status', '已排除');
                } },
            type: ("button"),
            ...{ class: ("exclude") },
        });
        const __VLS_24 = {}.CircleX;
        /** @type { [typeof __VLS_components.CircleX, ] } */ ;
        // @ts-ignore
        const __VLS_25 = __VLS_asFunctionalComponent(__VLS_24, new __VLS_24({
            size: ((17)),
        }));
        const __VLS_26 = __VLS_25({
            size: ((17)),
        }, ...__VLS_functionalComponentArgsRest(__VLS_25));
    }
    else {
        __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
            ...{ class: ("empty-detail") },
        });
        const __VLS_30 = {}.ScanSearch;
        /** @type { [typeof __VLS_components.ScanSearch, ] } */ ;
        // @ts-ignore
        const __VLS_31 = __VLS_asFunctionalComponent(__VLS_30, new __VLS_30({
            size: ((28)),
            'aria-hidden': ("true"),
        }));
        const __VLS_32 = __VLS_31({
            size: ((28)),
            'aria-hidden': ("true"),
        }, ...__VLS_functionalComponentArgsRest(__VLS_31));
        __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
    }
    ['detail-panel', 'detail-title', 'section-label', 'risk-badge', 'analysis-image', 'evidence-grid', 'status-actions', 'confirm', 'exclude', 'empty-detail',];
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
            CheckCircle2: CheckCircle2,
            CircleX: CircleX,
            Flame: Flame,
            ScanSearch: ScanSearch,
            Wind: Wind,
            emit: emit,
            imageUrl: imageUrl,
        };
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

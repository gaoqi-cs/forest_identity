import { ref } from 'vue';
import { ImageUp, LoaderCircle, MapPin } from 'lucide-vue-next';
const emit = defineEmits();
const fileInput = ref(null);
const selectedFile = ref(null);
const locationName = ref('演示监测点');
const latitude = ref('26.0745');
const longitude = ref('119.2965');
const loading = ref(false);
const error = ref('');
function selectFile() { fileInput.value?.click(); }
function onFile(event) {
    selectedFile.value = event.target.files?.[0] ?? null;
    error.value = '';
}
async function analyze() {
    if (!selectedFile.value) {
        error.value = '请选择一张 JPG、PNG 或 WebP 图片。';
        return;
    }
    loading.value = true;
    error.value = '';
    const form = new FormData();
    form.append('image', selectedFile.value);
    form.append('location_name', locationName.value);
    form.append('latitude', latitude.value);
    form.append('longitude', longitude.value);
    try {
        const response = await fetch('/api/v1/analysis', { method: 'POST', body: form });
        const payload = await response.json();
        if (!response.ok)
            throw new Error(payload.detail ?? '识别任务提交失败');
        emit('complete', payload);
    }
    catch (reason) {
        error.value = reason instanceof Error ? reason.message : '网络异常，请检查后端服务。';
    }
    finally {
        loading.value = false;
    }
}
; /* PartiallyEnd: #3632/scriptSetup.vue */
function __VLS_template() {
    const __VLS_ctx = {};
    let __VLS_components;
    let __VLS_directives;
    __VLS_elementAsFunction(__VLS_intrinsicElements.section, __VLS_intrinsicElements.section)({
        ...{ class: ("analysis-tool") },
        'aria-labelledby': ("analysis-title"),
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("tool-heading") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
        ...{ class: ("section-label") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.h2, __VLS_intrinsicElements.h2)({
        id: ("analysis-title"),
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ class: ("baseline-tag") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.button, __VLS_intrinsicElements.button)({
        ...{ onClick: (__VLS_ctx.selectFile) },
        ...{ class: ("drop-zone") },
        type: ("button"),
    });
    const __VLS_0 = {}.ImageUp;
    /** @type { [typeof __VLS_components.ImageUp, ] } */ ;
    // @ts-ignore
    const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
        size: ((28)),
        'aria-hidden': ("true"),
    }));
    const __VLS_2 = __VLS_1({
        size: ((28)),
        'aria-hidden': ("true"),
    }, ...__VLS_functionalComponentArgsRest(__VLS_1));
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
    (__VLS_ctx.selectedFile?.name ?? '选择图像文件');
    __VLS_elementAsFunction(__VLS_intrinsicElements.small, __VLS_intrinsicElements.small)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.input)({
        ...{ onChange: (__VLS_ctx.onFile) },
        ref: ("fileInput"),
        ...{ class: ("sr-only") },
        type: ("file"),
        accept: ("image/jpeg,image/png,image/webp"),
    });
    // @ts-ignore navigation for `const fileInput = ref()`
    /** @type { typeof __VLS_ctx.fileInput } */ ;
    __VLS_elementAsFunction(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
        ...{ class: ("field-grid") },
    });
    __VLS_elementAsFunction(__VLS_intrinsicElements.label, __VLS_intrinsicElements.label)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.input)({
        maxlength: ("120"),
    });
    (__VLS_ctx.locationName);
    __VLS_elementAsFunction(__VLS_intrinsicElements.label, __VLS_intrinsicElements.label)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
    const __VLS_6 = {}.MapPin;
    /** @type { [typeof __VLS_components.MapPin, ] } */ ;
    // @ts-ignore
    const __VLS_7 = __VLS_asFunctionalComponent(__VLS_6, new __VLS_6({
        size: ((14)),
        'aria-hidden': ("true"),
    }));
    const __VLS_8 = __VLS_7({
        size: ((14)),
        'aria-hidden': ("true"),
    }, ...__VLS_functionalComponentArgsRest(__VLS_7));
    __VLS_elementAsFunction(__VLS_intrinsicElements.input)({
        inputmode: ("decimal"),
    });
    (__VLS_ctx.latitude);
    __VLS_elementAsFunction(__VLS_intrinsicElements.label, __VLS_intrinsicElements.label)({});
    __VLS_elementAsFunction(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({});
    const __VLS_12 = {}.MapPin;
    /** @type { [typeof __VLS_components.MapPin, ] } */ ;
    // @ts-ignore
    const __VLS_13 = __VLS_asFunctionalComponent(__VLS_12, new __VLS_12({
        size: ((14)),
        'aria-hidden': ("true"),
    }));
    const __VLS_14 = __VLS_13({
        size: ((14)),
        'aria-hidden': ("true"),
    }, ...__VLS_functionalComponentArgsRest(__VLS_13));
    __VLS_elementAsFunction(__VLS_intrinsicElements.input)({
        inputmode: ("decimal"),
    });
    (__VLS_ctx.longitude);
    if (__VLS_ctx.error) {
        __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
            ...{ class: ("form-error") },
            role: ("alert"),
        });
        (__VLS_ctx.error);
    }
    __VLS_elementAsFunction(__VLS_intrinsicElements.button, __VLS_intrinsicElements.button)({
        ...{ onClick: (__VLS_ctx.analyze) },
        ...{ class: ("primary-action") },
        type: ("button"),
        disabled: ((__VLS_ctx.loading)),
    });
    if (__VLS_ctx.loading) {
        const __VLS_18 = {}.LoaderCircle;
        /** @type { [typeof __VLS_components.LoaderCircle, ] } */ ;
        // @ts-ignore
        const __VLS_19 = __VLS_asFunctionalComponent(__VLS_18, new __VLS_18({
            ...{ class: ("spin") },
            size: ((18)),
            'aria-hidden': ("true"),
        }));
        const __VLS_20 = __VLS_19({
            ...{ class: ("spin") },
            size: ((18)),
            'aria-hidden': ("true"),
        }, ...__VLS_functionalComponentArgsRest(__VLS_19));
    }
    else {
        const __VLS_24 = {}.ImageUp;
        /** @type { [typeof __VLS_components.ImageUp, ] } */ ;
        // @ts-ignore
        const __VLS_25 = __VLS_asFunctionalComponent(__VLS_24, new __VLS_24({
            size: ((18)),
            'aria-hidden': ("true"),
        }));
        const __VLS_26 = __VLS_25({
            size: ((18)),
            'aria-hidden': ("true"),
        }, ...__VLS_functionalComponentArgsRest(__VLS_25));
    }
    (__VLS_ctx.loading ? '正在计算图像区域' : '开始识别并定位');
    __VLS_elementAsFunction(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
        ...{ class: ("tool-note") },
    });
    ['analysis-tool', 'tool-heading', 'section-label', 'baseline-tag', 'drop-zone', 'sr-only', 'field-grid', 'form-error', 'primary-action', 'spin', 'tool-note',];
    var __VLS_slots;
    var $slots;
    let __VLS_inheritedAttrs;
    var $attrs;
    const __VLS_refs = {
        'fileInput': __VLS_nativeElements['input'],
    };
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
            ImageUp: ImageUp,
            LoaderCircle: LoaderCircle,
            MapPin: MapPin,
            fileInput: fileInput,
            selectedFile: selectedFile,
            locationName: locationName,
            latitude: latitude,
            longitude: longitude,
            loading: loading,
            error: error,
            selectFile: selectFile,
            onFile: onFile,
            analyze: analyze,
        };
    },
    __typeEmits: {},
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
    __typeEmits: {},
    __typeRefs: {},
    __typeEl: {},
});
; /* PartiallyEnd: #4569/main.vue */

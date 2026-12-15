package com.outbook.smart.znmzdx.config;

import com.outbook.plugin.bootstrap.processor.interceptor.PluginInterceptorRegistry;
import org.junit.jupiter.api.Test;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.mock.web.MockHttpServletResponse;
import org.springframework.web.servlet.handler.MappedInterceptor;

import java.util.ArrayList;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;

/** 用本地列表模拟宿主注销，实际注册和请求转发由插件完成。 */
class LocalLifecycleTest {
    @Test
    void lifecycle() throws Exception {
        List<Object> host = new ArrayList<>();
        for (boolean enabled : new boolean[]{false, true, false, true, false}) {
            host.clear();
            if (enabled) {
                var registry = new PluginInterceptorRegistry("znmzdx");
                new AppListInterceptorRegister().registry(registry);
                host.addAll(registry.getInterceptors());
                assertThat(host).hasSize(1);
            }
            for (String path : List.of("/api/apps", "/api/third-party/apps", "/api/other/apps")) {
                var request = new MockHttpServletRequest("GET", path);
                request.addHeader("thirdPartyForward", "true");
                assertThat(AppListInterceptorRegister.isThirdPartyForward(request)).isFalse();
                var response = new MockHttpServletResponse();
                for (var entry : host) {
                    ((MappedInterceptor) entry).getInterceptor().preHandle(request, response, this);
                }
                boolean custom = enabled && !path.contains("other");
                assertThat(response.getForwardedUrl())
                        .isEqualTo(custom ? path.replace("/api/", "/api/znmzdx/custom/") : null);
                assertThat(AppListInterceptorRegister.isThirdPartyForward(request))
                        .isEqualTo(custom && path.contains("third-party"));
            }
        }
    }
}

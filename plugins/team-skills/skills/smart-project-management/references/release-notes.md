# 交付 JAR 发行说明

稳定、候选、热修包都按技能内 assets/RELEASE-NOTES.md 顺序在打包模块 src/main/resources/META-INF/RELEASE-NOTES.md 维护 UTF-8 累计记录。标题为插件标识，最新完整版本含后缀排首节，注明日期与至少一项实际效果。按需写热修影响版本、最低基座、依赖、配置、迁移和回退限制。删除空节与占位符。热修沿用来源线历史，移植按目标线实际交付记录，首次补录只用可靠记录。

```sh
jar tf "$artifact" | grep -Fxc 'META-INF/RELEASE-NOTES.md'
unzip -p "$artifact" META-INF/RELEASE-NOTES.md
```

最终包条目恰好一份，可读、有实际变化、历史保留，标识与首版号匹配包内元数据。否则修复重建。

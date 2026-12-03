# Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace

| Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Application.Visuals.ValueRenderersnamespace contains classes used for rendering individual values. They can also be used to render marker labels using theSetLabelRenderermethod or theSetRenderermethod for tooltips .
The built-in renderers are available in ValueRendererTypeIdentifiers. The renderers can be used to specify how a TableColumn should be rendered.

The collection of ValueRenderers available to the end-user can be extended. CustomValueRendererFactoryTRenderer, TSettings for the base class that needs to be implemented in order to extend the application with new functionality.

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [GeometryRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_GeometryRendererSettings.md) | Renderer settings for the GeometryRenderer. |
|   | [GeometryRendererSettingsPropertyNames](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_GeometryRendererSettings_PropertyNames.md) | Contains property name constants for the public properties of GeometryRendererSettings. |
|   | [ImageFromUrlRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ImageFromUrlRendererSettings.md) | Renderer settings for the ImageFromUrlRenderer. This renderer fetches images from a URL and renders them. |
|   | [ImageFromUrlRendererSettingsPropertyNames](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ImageFromUrlRendererSettings_PropertyNames.md) | Contains property name constants for the public properties of ImageFromUrlRendererSettings. |
|   | [LinkValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_LinkValueRendererSettings.md) | Renderer settings for the link value renderer. |
|   | [LinkValueRendererSettingsPropertyNames](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_LinkValueRendererSettings_PropertyNames.md) | Contains property name constants for the public properties of LinkValueRendererSettings. |
|   | [ValueRenderer](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md) | A class responsible for rendering data values in columns. |
|   | [ValueRendererArgs](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererArgs.md) | Renderer settings used by a ValueRenderer when rendering a data value. |
|   | [ValueRendererResult](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererResult.md) | A class representing the result from a ValueRenderer. |
|   | [ValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings.md) | An abstract class for a model to be used by a ValueRenderer. |
|   | [ValueRendererSettingsPropertyNames](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings_PropertyNames.md) | Contains property name constants for the public properties of ValueRendererSettings. |
|   | [ValueRendererTypeIdentifiers](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererTypeIdentifiers.md) | Defines the type identifiers for built-in value renderers. |
|   | [VirtualValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings.md) | VirtualValueRenderer is a composite renderer, that uses a virtual column producer to get data and then render it using another renderer. VirtualValueRenderer can be used for labels in map chart and scatter plot, and in ExpressionDetailItem. VirtualValueRenderer can not be used in table plot. |
|   | [VirtualValueRendererSettingsPropertyNames](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings_PropertyNames.md) | Contains property name constants for the public properties of VirtualValueRendererSettings. |

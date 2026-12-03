# CustomValueRenderer Class

| CustomValueRenderer Class | Spotfire 15.1 API Reference |
| --- | --- |
Extension point for custom value renderers.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.Visuals.ValueRenderersValueRenderer](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md)Spotfire.Dxp.Application.ExtensionCustomValueRendererNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomValueRenderer : ValueRenderer
```

The CustomValueRenderer type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomValueRenderer](M_Spotfire_Dxp_Application_Extension_CustomValueRenderer__ctor.md) | Initializes a new instance of the CustomValueRenderer class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer_Dispose.md) | Implements IDisposable.(Inherited from[ValueRenderer](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md).) |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer_Dispose_1.md) | Implements the IDisposable pattern.(Inherited from[ValueRenderer](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RenderCore](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer_RenderCore.md) | Renders a data value using specific render settings. Override this method to create a custom renderer.(Inherited from[ValueRenderer](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
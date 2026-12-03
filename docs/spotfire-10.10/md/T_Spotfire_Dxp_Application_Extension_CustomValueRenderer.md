# CustomValueRenderer Class

| CustomValueRenderer Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Extension point for custom value renderers.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.Visuals.ValueRenderersValueRenderer](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md)Spotfire.Dxp.Application.ExtensionCustomValueRendererNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RenderCore](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer_RenderCore.md) | Renders a data value using specific render settings. Override this method to create a custom renderer.(Inherited from[ValueRenderer](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
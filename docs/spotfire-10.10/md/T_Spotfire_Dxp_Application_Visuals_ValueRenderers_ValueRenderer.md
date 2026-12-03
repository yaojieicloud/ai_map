# ValueRenderer Class

| ValueRenderer Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A class responsible for rendering data values in columns.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.ValueRenderersValueRenderer[Spotfire.Dxp.Application.ExtensionCustomValueRenderer](T_Spotfire_Dxp_Application_Extension_CustomValueRenderer.md)Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class ValueRenderer : IDisposable
```

The ValueRenderer type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer_Dispose.md) | Implements IDisposable. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer_Dispose_1.md) | Implements the IDisposable pattern. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RenderCore](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRenderer_RenderCore.md) | Renders a data value using specific render settings. Override this method to create a custom renderer. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)
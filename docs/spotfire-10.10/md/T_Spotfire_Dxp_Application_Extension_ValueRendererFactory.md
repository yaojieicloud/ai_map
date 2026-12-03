# ValueRendererFactory Class

| ValueRendererFactory Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
An abstract class defining a factory for value renderers.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionValueRendererFactory[Spotfire.Dxp.Application.ExtensionValueRendererFactoryTRenderer, TSettings](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class ValueRendererFactory
```

The ValueRendererFactory type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [SupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md) | Override this method to tell that CreateRendererCore should be called instead of deprecated CreateRendererCore(TSettings). |
|   | [TypeId](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_TypeId.md) | Gets the TypeIdentifier for the factory. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetCachingBehaviorCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_GetCachingBehaviorCore.md) | Override this method to specify a caching behavior. This method is only called if the factory supports create renderer without parameters. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetRendererMatchCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_GetRendererMatchCore.md) | Override this method to indicate whether the created value renderer can support the specified content type and data type. |
|   | [GetThreadingModelCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_GetThreadingModelCore.md) | Override this method to specify a threading model. Default is one dedicated thread. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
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
# CustomValueRendererFactoryTRenderer, TSettings Class

| CustomValueRendererFactoryTRenderer, TSettings Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for factories that create a[CustomValueRenderer](T_Spotfire_Dxp_Application_Extension_CustomValueRenderer.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md)[Spotfire.Dxp.Application.ExtensionValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)TRenderer,TSettingsSpotfire.Dxp.Application.ExtensionCustomValueRendererFactoryTRenderer, TSettingsNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomValueRendererFactory<TRenderer, TSettings> : ValueRendererFactory<TRenderer, TSettings> where TRenderer : CustomValueRenderer where TSettings : CustomValueRendererSettings
```

##### Type Parameters
TRendererThe type of the renderer class.TSettingsThe type of the renderer settings class.
The CustomValueRendererFactoryTRenderer, TSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomValueRendererFactoryTRenderer, TSettings(CustomTypeIdentifier)](M_Spotfire_Dxp_Application_Extension_CustomValueRendererFactory_2__ctor.md) | Initializes a new instance of the CustomValueRendererFactoryTRenderer, TSettings class. |
|   | [CustomValueRendererFactoryTRenderer, TSettings(CustomTypeIdentifier, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomValueRendererFactory_2__ctor_1.md) | Initializes a new instance of the CustomValueRendererFactoryTRenderer, TSettings class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [SupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md) | Override this method to tell that CreateRendererCore should be called instead of deprecated CreateRendererCore(TSettings).(Inherited from[ValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_TypeId.md) | Gets the TypeIdentifier for the factory.(Inherited from[ValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateRendererCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2_CreateRendererCore.md) | Override this method to create a renderer. Called if SupportsCreateRendererCore returns true.(Inherited from[ValueRendererFactoryTRenderer, TSettings](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md).) |
|   | [CreateRendererCore(TSettings)](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2_CreateRendererCore_1.md) | Obsolete.Returns a renderer, initialized using specific renderer settings.(Inherited from[ValueRendererFactoryTRenderer, TSettings](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md).) |
|   | [CreateRendererSettingsCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2_CreateRendererSettingsCore.md) | Returns default renderer settings.(Inherited from[ValueRendererFactoryTRenderer, TSettings](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetCachingBehaviorCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_GetCachingBehaviorCore.md) | Override this method to specify a caching behavior. This method is only called if the factory supports create renderer without parameters.(Inherited from[ValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md).) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetModelKeyCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2_GetModelKeyCore.md) | Override this method to specify a model key for caching. The default implementation throws.(Inherited from[ValueRendererFactoryTRenderer, TSettings](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md).) |
|   | [GetRendererMatchCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_GetRendererMatchCore.md) | Override this method to indicate whether the created value renderer can support the specified content type and data type.(Inherited from[ValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md).) |
|   | [GetThreadingModelCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_GetThreadingModelCore.md) | Override this method to specify a threading model. Default is one dedicated thread.(Inherited from[ValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Value renderer factories are made available to the application

            by overriding the[RegisterValueRenderers(AddInValueRendererRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterValueRenderers.md)method.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
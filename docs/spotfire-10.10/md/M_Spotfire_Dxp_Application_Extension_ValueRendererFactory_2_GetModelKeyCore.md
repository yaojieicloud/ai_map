# ValueRendererFactoryTRenderer, TSettingsGetModelKeyCore Method

| ValueRendererFactoryTRenderer, TSettingsGetModelKeyCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to specify a model key for caching.

            The default implementation throws.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual Object GetModelKeyCore( TSettings settings )
```

##### Parameters
settingsType:[TSettings](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)The settings.
##### Return Value
Type:ObjectA model key.
## Remarks

---
The method is called provided[SupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)and[GetCachingBehaviorCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_GetCachingBehaviorCore.md)have been overridden.

            Allowed return types are:
- string
- int
- uint
- short
- ushort
- byte
- DateTime
- TimeSpan
- float
- double
- decimal
- long
- bool

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ValueRendererFactoryTRenderer, TSettings Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
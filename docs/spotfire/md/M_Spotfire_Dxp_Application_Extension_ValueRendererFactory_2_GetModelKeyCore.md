# ValueRendererFactoryTRenderer, TSettingsGetModelKeyCore Method

| ValueRendererFactoryTRenderer, TSettingsGetModelKeyCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to specify a model key for caching.

            The default implementation throws.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ValueRendererFactoryTRenderer, TSettings Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
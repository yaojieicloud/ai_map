# ValueRendererFactoryTRenderer, TSettingsGetModelKeyCore Method

| ValueRendererFactoryTRenderer, TSettingsGetModelKeyCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to specify a model key for caching.

            The default implementation throws.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ValueRendererFactoryTRenderer, TSettings Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
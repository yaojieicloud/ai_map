# ValueRendererFactorySupportsCreateRendererCore Property

| ValueRendererFactorySupportsCreateRendererCore Property | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to tell that[CreateRendererCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2_CreateRendererCore.md)should be called instead of deprecated[CreateRendererCore(TSettings)](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2_CreateRendererCore_1.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual bool SupportsCreateRendererCore { get; }
```

##### Property Value
Type:Booleantrueif the value renderer should be created using no

            parameters.
## Remarks

---

- Default is false, only to be compatible with earlier versions. Preferred is true and should be used whenever possible.
- When overriding this method, CreateRendererCore, GetCachingBehaviorCore and GetModelKeyCore(TSettings) must be overridden.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ValueRendererFactory Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
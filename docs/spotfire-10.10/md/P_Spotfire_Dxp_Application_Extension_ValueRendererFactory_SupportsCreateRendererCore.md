# ValueRendererFactorySupportsCreateRendererCore Property

| ValueRendererFactorySupportsCreateRendererCore Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to tell that[CreateRendererCore](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2_CreateRendererCore.md)should be called instead of deprecated[CreateRendererCore(TSettings)](M_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2_CreateRendererCore_1.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ValueRendererFactory Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
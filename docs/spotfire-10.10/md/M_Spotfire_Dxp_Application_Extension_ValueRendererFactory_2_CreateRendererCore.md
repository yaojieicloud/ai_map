# ValueRendererFactoryTRenderer, TSettingsCreateRendererCore Method

| ValueRendererFactoryTRenderer, TSettingsCreateRendererCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to create a renderer.

            Called if[SupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)returnstrue.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual TRenderer CreateRendererCore()
```

##### Return Value
Type:[TRenderer](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)A renderer.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotImplementedException | Thrown if this method has not been overridden or this method is called by the sub class. |

## Remarks

---
Remove any call to base.CreateRendererCore when overriding this method.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ValueRendererFactoryTRenderer, TSettings Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)CreateRendererCore Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[ValueRendererFactorySupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)
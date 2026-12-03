# ValueRendererFactoryTRenderer, TSettingsCreateRendererCore Method

| ValueRendererFactoryTRenderer, TSettingsCreateRendererCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to create a renderer.

            Called if[SupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)returnstrue.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ValueRendererFactoryTRenderer, TSettings Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)CreateRendererCore Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[ValueRendererFactorySupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)
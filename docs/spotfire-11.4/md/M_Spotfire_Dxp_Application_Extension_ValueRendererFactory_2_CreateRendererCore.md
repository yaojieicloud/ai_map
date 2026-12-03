# ValueRendererFactoryTRenderer, TSettingsCreateRendererCore Method

| ValueRendererFactoryTRenderer, TSettingsCreateRendererCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to create a renderer.

            Called if[SupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)returnstrue.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ValueRendererFactoryTRenderer, TSettings Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md)CreateRendererCore Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[ValueRendererFactorySupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)
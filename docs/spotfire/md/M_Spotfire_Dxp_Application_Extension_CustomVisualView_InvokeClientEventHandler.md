# CustomVisualViewInvokeClientEventHandler Method

| CustomVisualViewInvokeClientEventHandler Method | Spotfire 15.1 API Reference |
| --- | --- |
Invokes the client event handler specified by name.

            A call to this method will result in a call to a function previously registered in the HTML/Javascript part of the UI

            withSpotfire.addEventHandler("myHandlerName", function);Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected void InvokeClientEventHandler( string name, string args )
```

##### Parameters
nameType:SystemStringThe event handler name.argsType:SystemStringThe arguments to pass to the event handler.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomVisualView Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
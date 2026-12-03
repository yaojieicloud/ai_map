# CustomVisualViewInvokeClientEventHandler Method

| CustomVisualViewInvokeClientEventHandler Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Invokes the client event handler specified by name.

            A call to this method will result in a call to a function previously registered in the HTML/Javascript part of the UI

            withSpotfire.addEventHandler("myHandlerName", function);Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomVisualView Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
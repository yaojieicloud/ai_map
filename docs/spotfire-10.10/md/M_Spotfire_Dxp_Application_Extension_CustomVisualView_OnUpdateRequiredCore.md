# CustomVisualViewOnUpdateRequiredCore Method

| CustomVisualViewOnUpdateRequiredCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method and callInvokeClientEventHandler()to make the HTML/Javascript part of the UI re-render itself.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected abstract void OnUpdateRequiredCore()
```

## Remarks

---
This method is called when the framework detects that aSpotfire.read(...)call from the UI (made on a background thread) has 

            read a value from the model that is no longer up to date with the latest changes made to the live document on the ApplicationThread.

            Failure to re-render the UI in this case can result in a "dead" UI where event handlers added with[AddEventHandler(ExternalEventHandler, Trigger)](M_Spotfire_Dxp_Application_Extension_CustomVisualView_AddEventHandler.md)are 

            no longer called.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomVisualView Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
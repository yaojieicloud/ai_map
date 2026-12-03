# CustomVisualViewOnUpdateRequiredCore Method

| CustomVisualViewOnUpdateRequiredCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method and callInvokeClientEventHandler()to make the HTML/Javascript part of the UI re-render itself.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomVisualView Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
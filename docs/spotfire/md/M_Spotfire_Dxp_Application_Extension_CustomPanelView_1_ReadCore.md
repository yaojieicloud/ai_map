# CustomPanelViewTReadCore Method

| CustomPanelViewTReadCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to read from the snapshot node using the specified arguments.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual string ReadCore( string method, string args, T snapshotNode )
```

##### Parameters
methodType:SystemStringThe method. This string can be used to switch on what the UI needs to perform and

            how the argument shall be interpreted.argsType:SystemStringThe arguments. Typically a serialized JSON object passed from the associated UI.snapshotNodeType:[T](T_Spotfire_Dxp_Application_Extension_CustomPanelView_1.md)A readonly snapshot of the[CustomPanel](T_Spotfire_Dxp_Application_Extension_CustomPanel.md)node in the document that this[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md)implements view for.
##### Return Value
Type:StringThe result, typically a JSON serialized object.
## Remarks

---
This method is called on a background thread and may only read the[CustomPanel](T_Spotfire_Dxp_Application_Extension_CustomPanel.md)that is passed as thesnapshotNodeparameter.

            To call this method from the HTML/Javascript UI, useSpotfire.read("method", args, callback);The specifiedcallbackwill then be invoked with the string returned by this method.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomPanelViewT Class](T_Spotfire_Dxp_Application_Extension_CustomPanelView_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
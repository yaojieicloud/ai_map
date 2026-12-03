# CustomVisualViewTReadCore Method

| CustomVisualViewTReadCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to read from the snapshot node using the specified arguments.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual string ReadCore( string method, string args, T snapshotNode )
```

##### Parameters
methodType:SystemStringThe method. This string can be used to switch on what the UI needs to perform and

            how the argument shall be interpreted.argsType:SystemStringThe arguments. Typically a serialized JSON object passed from the associated UI.snapshotNodeType:[T](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)A readonly snapshot of the[CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md)node in the document that this[CustomVisualView](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)implements view for.
##### Return Value
Type:StringThe result, typically a JSON serialized object.
## Remarks

---
This method is called on a background thread and may only read the[CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md)that is passed as thesnapshotNodeparameter.

            To call this method from the HTML/Javascript UI, useSpotfire.read("method", args, callback);The specifiedcallbackwill then be invoked with the string returned by this method.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomVisualViewT Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
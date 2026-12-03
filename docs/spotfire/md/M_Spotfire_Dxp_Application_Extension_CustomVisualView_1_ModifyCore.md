# CustomVisualViewTModifyCore Method

| CustomVisualViewTModifyCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to modify the live node using the specified arguments.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void ModifyCore( string method, string args, T liveNode )
```

##### Parameters
methodType:SystemStringThe method. This string can be used to switch on what the UI needs to perform and

            how the argument shall be interpreted.argsType:SystemStringThe arguments. Typically a serialized JSON object passed from the associated UI.liveNodeType:[T](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)The live node that is to be modified. That is, the[CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md)node in the document that this[CustomVisualView](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)implements view for.
## Remarks

---
This method is called on the Application Thread and may modify the Custom Visual that is passed as theliveNodeparameter.

            To call this method from the HTML/Javascript UI, useSpotfire.modify("method", args);
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomVisualViewT Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
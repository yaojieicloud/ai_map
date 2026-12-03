# CustomVisualViewTGetResourceCore Method

| CustomVisualViewTGetResourceCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to serve GET requests made by the client.

            This method is called with an emptypathvalue when the UI is initialized.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual HttpContent GetResourceCore( string path, NameValueCollection query, T snapshotNode )
```

##### Parameters
pathType:SystemStringThe path of the resource to get.queryType:System.Collections.SpecializedNameValueCollectionThe parameters of the GET request query string.snapshotNodeType:[T](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)The snapshot node.
##### Return Value
Type:[HttpContent](T_Spotfire_Dxp_Application_HttpContent.md)The resource.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomVisualViewT Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
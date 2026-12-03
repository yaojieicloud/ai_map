# CustomVisualViewTGetResourceCore Method

| CustomVisualViewTGetResourceCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to serve GET requests made by the client.

            This method is called with an emptypathvalue when the UI is initialized.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomVisualViewT Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
# CustomVisualViewTResolveContentType Method

| CustomVisualViewTResolveContentType Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to determine the content type of the file specified by path.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected static string ResolveContentType( string path )
```

##### Parameters
pathType:SystemStringThe path.
##### Return Value
Type:StringThe content type, such as "text/html", "image/png" or similar depending on the extension of the path. 

            Defaults to "application/octet-stream" if the extension is not recognized.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomVisualViewT Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
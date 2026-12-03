# CustomVisualViewTResolveContentType Method

| CustomVisualViewTResolveContentType Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to determine the content type of the file specified by path.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomVisualViewT Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
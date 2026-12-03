# WebRequestFactoryCreateHttpWebRequest Method

| WebRequestFactoryCreateHttpWebRequest Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates aHttpWebRequestusing the standard .NET HTTP client.Namespace:[Spotfire.Dxp.Framework.HttpClient](N_Spotfire_Dxp_Framework_HttpClient.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use WebRequest.CreateHttp or WebRequest.CreateDefault to create requests.")] public static HttpWebRequest CreateHttpWebRequest( Uri uri )
```

##### Parameters
uriType:SystemUriThe URI for which to create the request.
##### Return Value
Type:HttpWebRequestA newHttpWebRequestfor the specificuri.
## Version Information

---

##### 
Supported in: 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[WebRequestFactory Class](T_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory.md)[Spotfire.Dxp.Framework.HttpClient Namespace](N_Spotfire_Dxp_Framework_HttpClient.md)
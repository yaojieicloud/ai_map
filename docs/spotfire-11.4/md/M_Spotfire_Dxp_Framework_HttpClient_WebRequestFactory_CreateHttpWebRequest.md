# WebRequestFactoryCreateHttpWebRequest Method

| WebRequestFactoryCreateHttpWebRequest Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
This API is obsolete instead useCreateHttp(Uri).Namespace:[Spotfire.Dxp.Framework.HttpClient](N_Spotfire_Dxp_Framework_HttpClient.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use WebRequest.CreateHttp(Uri) to create a requests.")] public static HttpWebRequest CreateHttpWebRequest( Uri uri )
```

##### Parameters
uriType:SystemUriThe URI for which to create the request.
##### Return Value
Type:HttpWebRequestA newHttpWebRequestfor the specificuri.
## Version Information

---

##### 
Supported in: 7.11Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[WebRequestFactory Class](T_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory.md)[Spotfire.Dxp.Framework.HttpClient Namespace](N_Spotfire_Dxp_Framework_HttpClient.md)
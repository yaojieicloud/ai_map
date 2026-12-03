# ConnectivityServiceServerInternalUri Property

| ConnectivityServiceServerInternalUri Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the internal Uri of the Spotfire Server currently connected to.

            This should not be used when displaying links to the server, library or the Web Player. In that case use[ServerPublicUri](P_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService_ServerPublicUri.md)instead.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use ServerPublicUri instead.")] public Uri ServerInternalUri { get; }
```

##### Property Value
Type:Uri
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the client is not online. |

## Remarks

---
When executing the Web Player and Automation Services services this property will return the Uri using the back-end port of the Spotfire server.

            Because users/clients do not have access to this port, this property should not be used when displaying links to the server.
Also, in a clustered environment, this Uri might differ from the one configured as "Public Address" in the Spotfire Server. For this reason, this Uri might differ from the one in ServerPublicUri also in the client.

Always check if the client is online, using IsOnline, before using this function.

## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[ConnectivityService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)
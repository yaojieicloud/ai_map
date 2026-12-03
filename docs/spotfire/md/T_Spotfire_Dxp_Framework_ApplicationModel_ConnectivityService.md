# ConnectivityService Class

| ConnectivityService Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides information about the Spotfire Server, such as its 

            URL, whether or not it is currently available, etc.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelConnectivityServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ConnectivityService : IDisposable
```

The ConnectivityService type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IsOnline](P_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService_IsOnline.md) | Gets a value indicating whether or not the application is online and is connected to a Spotfire server. |
|   | [ServerInternalUri](P_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService_ServerInternalUri.md) | Obsolete.Gets the internal Uri of the Spotfire Server currently connected to. This should not be used when displaying links to the server, library or the Web Player. In that case use ServerPublicUri instead. |
|   | [ServerPublicUri](P_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService_ServerPublicUri.md) | Gets the public Uri of the Spotfire Server currently connected to. This will be the Uri configured as "Public Address" in the Spotfire server configuration. This Uri should always be used when displaying links to the server, to library files or to the Web Player. |
|   | [ServerUri](P_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService_ServerUri.md) | Obsolete.Gets the URL of the Spotfire Server currently being connected to. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IDisposableDispose](M_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService_System_IDisposable_Dispose.md) | The dispose method. |
Top
## Remarks

---
An instance of this class is always available as an application level

            service and can be accessed using one of theGetServicemethods

            available in the caller context.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)
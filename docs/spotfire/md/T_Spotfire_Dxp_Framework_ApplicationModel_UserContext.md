# UserContext Class

| UserContext Class | Spotfire 15.1 API Reference |
| --- | --- |
Holds the information about the currently authenticated user.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelUserContextNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class UserContext
```

The UserContext type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DisplayName](P_Spotfire_Dxp_Framework_ApplicationModel_UserContext_DisplayName.md) | Gets the display name of the user. |
|   | [Domain](P_Spotfire_Dxp_Framework_ApplicationModel_UserContext_Domain.md) | Gets the domain the user belongs to. This can be an actual LDAP domain or an internal Spotfire domain. |
|   | [Groups](P_Spotfire_Dxp_Framework_ApplicationModel_UserContext_Groups.md) | Gets the names of the groups the user belongs to. |
|   | [IsAuthenticated](P_Spotfire_Dxp_Framework_ApplicationModel_UserContext_IsAuthenticated.md) | Gets a value indicating whether the user is authenticated. When working offline in the client or when Spotfire Desktop is used, this will be false. |
|   | [Username](P_Spotfire_Dxp_Framework_ApplicationModel_UserContext_Username.md) | Gets the username of the user. This can have the domain name included or contain only the user name. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsInRole](M_Spotfire_Dxp_Framework_ApplicationModel_UserContext_IsInRole.md) | Determines whether the user has the specific role. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
An instance of this class is always available as a user level
            service and can be accessed using one of theGetServicemethods
            available in the caller context.
When a user works offline in the client, this class will contain the cached information from the previous session. In that case IsAuthenticated will be false.

In Spotfire Desktop client, i.e. no connection to a server, this class will contain the username of the current Windows account taken from UserName. In that case IsAuthenticated will be false.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)
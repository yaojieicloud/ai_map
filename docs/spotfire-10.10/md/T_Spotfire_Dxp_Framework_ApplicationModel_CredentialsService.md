# CredentialsService Class

| CredentialsService Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The CredentialsService class is available as a user-level service.

            It can be used to store credentials for the current user. Set credentials

            are available until the user session ends - typically when the application 

            or web browser is closed.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelCredentialsServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class CredentialsService : IDisposable
```

The CredentialsService type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService_Dispose.md) | Releases unmanaged and - optionally - managed resources |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasCredentials](M_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService_HasCredentials.md) | Determines whether credentials exist for the specified key. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RemoveCredentials](M_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService_RemoveCredentials.md) | Removes the credentials for the specified key. |
|   | [SetCredentialsTCredentials](M_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService_SetCredentials__1.md) | Sets the credentials for the specified key. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetCredentialsTCredentials](M_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService_TryGetCredentials__1.md) | Tries to get the credentials for the specified key. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IDisposableDispose](M_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService_System_IDisposable_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting unmanaged resources. |
Top
## Remarks

---
This service can be called from any thread, but the thread must be 

            associated with the same user as the service.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)
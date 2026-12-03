# CredentialsServiceTryGetCredentialsTCredentials Method

| CredentialsServiceTryGetCredentialsTCredentials Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the credentials for the specified key.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetCredentials<TCredentials>( Object key, out TCredentials credentials ) where TCredentials : class
```

##### Parameters
keyType:SystemObjectThe credentials key.credentialsType:TCredentialsThe credentials.
##### Type Parameters
TCredentialsThe type of the credentials.
##### Return Value
Type:Booleantrueif credentials exist for the specified key; otherwise,false.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CredentialsService Class](T_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)
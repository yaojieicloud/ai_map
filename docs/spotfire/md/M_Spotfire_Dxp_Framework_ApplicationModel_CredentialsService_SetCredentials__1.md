# CredentialsServiceSetCredentialsTCredentials Method

| CredentialsServiceSetCredentialsTCredentials Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the credentials for the specified key.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void SetCredentials<TCredentials>( Object key, TCredentials credentials ) where TCredentials : class
```

##### Parameters
keyType:SystemObjectThe credentials key.credentialsType:TCredentialsThe credentials.
##### Type Parameters
TCredentialsThe type of the credentials.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CredentialsService Class](T_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)
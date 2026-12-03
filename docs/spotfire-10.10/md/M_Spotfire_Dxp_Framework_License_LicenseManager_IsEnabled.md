# LicenseManagerIsEnabled Method

| LicenseManagerIsEnabled Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Determines whether the specified licensed function is enabled.Namespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool IsEnabled( LicensedFunction licensedFunction )
```

##### Parameters
licensedFunctionType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The licensed function to query. May not be null.
##### Return Value
Type:Booleantrueif the specified licensed function is enabled; 

            otherwise,false.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IflicensedFunctionisnull. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LicenseManager Class](T_Spotfire_Dxp_Framework_License_LicenseManager.md)[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)
# LicenseManagerIsEnabled Method

| LicenseManagerIsEnabled Method | Spotfire 15.1 API Reference |
| --- | --- |
Determines whether the specified licensed function is enabled.Namespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LicenseManager Class](T_Spotfire_Dxp_Framework_License_LicenseManager.md)[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)
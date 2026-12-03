# LicenseManagerIsEnabled Method

| LicenseManagerIsEnabled Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Determines whether the specified licensed function is enabled.Namespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LicenseManager Class](T_Spotfire_Dxp_Framework_License_LicenseManager.md)[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)
# LicenseCompare Method

| LicenseCompare Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Compares two license functions.Namespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This method is no longer called by Spotfire.")] public virtual int Compare( LicensedFunction lf1, LicensedFunction lf2 )
```

##### Parameters
lf1Type:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The license function to be compared to lf2.lf2Type:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The license function to be compared to lf1.
##### Return Value
Type:Int32-1 if lf1 is smaller than lf2, 0 if lf1=lf2, 1 if lf1 is larger than lf2.
## Version Information

---

##### 
Supported in: 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5
## See Also

---

##### Reference
[License Class](T_Spotfire_Dxp_Framework_License_License.md)[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)
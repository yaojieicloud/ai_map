# LicenseCompare Method

| LicenseCompare Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Compares two license functions.Namespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract int Compare( LicensedFunction lf1, LicensedFunction lf2 )
```

##### Parameters
lf1Type:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The license function to be compared to lf2.lf2Type:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The license function to be compared to lf1.
##### Return Value
Type:Int32-1 if lf1 is smaller than lf2, 0 if lf1=lf2, 1 if lf1 is larger than lf2.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[License Class](T_Spotfire_Dxp_Framework_License_License.md)[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)
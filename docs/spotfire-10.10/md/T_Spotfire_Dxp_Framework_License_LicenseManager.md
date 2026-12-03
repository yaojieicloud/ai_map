# LicenseManager Class

| LicenseManager Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The LicenseManager is an application wide service that provides 
            information on which[LicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)that are enabled.
            New instances of this manager cannot be created. To access the one and
            only instance of this class, use one of the service provider methods
            available.
## Inheritance Hierarchy

---
SystemObjectReadOnlyServiceSpotfire.Dxp.Framework.LicenseLicenseManagerNamespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class LicenseManager : ReadOnlyService
```

The LicenseManager type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsEnabled](M_Spotfire_Dxp_Framework_License_LicenseManager_IsEnabled.md) | Determines whether the specified licensed function is enabled. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)
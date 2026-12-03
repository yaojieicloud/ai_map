# LicenseManager Class

| LicenseManager Class | Spotfire 15.1 API Reference |
| --- | --- |
The LicenseManager is an application wide service that provides
            information on which[LicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)that are enabled.
            New instances of this manager cannot be created. To access the one and
            only instance of this class, use one of the service provider methods
            available.
## Inheritance Hierarchy

---
SystemObjectReadOnlyServiceSpotfire.Dxp.Framework.LicenseLicenseManagerNamespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsEnabled](M_Spotfire_Dxp_Framework_License_LicenseManager_IsEnabled.md) | Determines whether the specified licensed function is enabled. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)
# InformationLinkDataSourceGetInformationLinkDescriptor Method (String)

| InformationLinkDataSourceGetInformationLinkDescriptor Method (String) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Get an[InformationLinkDescriptor](T_Spotfire_Dxp_Data_Import_InformationLinkDescriptor.md)corresponding to given identifier.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use the overload with a Guid informationLinkId instead.")] public static InformationLinkDescriptor GetInformationLinkDescriptor( string informationLinkId )
```

##### Parameters
informationLinkIdType:SystemStringThe unique identifier for the information link.
##### Return Value
Type:[InformationLinkDescriptor](T_Spotfire_Dxp_Data_Import_InformationLinkDescriptor.md)Information link descriptors or null (if not eavailable).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ImportException](T_Spotfire_Dxp_Data_Exceptions_ImportException.md) | If the application is offline, or if the request fails due to some internal error. |

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)GetInformationLinkDescriptor Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)
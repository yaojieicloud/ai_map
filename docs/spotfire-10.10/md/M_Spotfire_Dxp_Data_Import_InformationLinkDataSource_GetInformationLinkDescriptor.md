# InformationLinkDataSourceGetInformationLinkDescriptor Method (Guid)

| InformationLinkDataSourceGetInformationLinkDescriptor Method (Guid) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Get an[InformationLinkDescriptor](T_Spotfire_Dxp_Data_Import_InformationLinkDescriptor.md)corresponding to given identifier.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static InformationLinkDescriptor GetInformationLinkDescriptor( Guid informationLinkId )
```

##### Parameters
informationLinkIdType:SystemGuidThe unique identifier for the information link.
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)GetInformationLinkDescriptor Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)
# InformationLinkDataSourceGetInformationLinkDescriptor Method (Guid)

| InformationLinkDataSourceGetInformationLinkDescriptor Method (Guid) | Spotfire 15.1 API Reference |
| --- | --- |
Get an[InformationLinkDescriptor](T_Spotfire_Dxp_Data_Import_InformationLinkDescriptor.md)corresponding to given identifier.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)GetInformationLinkDescriptor Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)
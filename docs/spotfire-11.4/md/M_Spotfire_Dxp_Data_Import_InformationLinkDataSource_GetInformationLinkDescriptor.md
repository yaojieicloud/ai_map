# InformationLinkDataSourceGetInformationLinkDescriptor Method (Guid)

| InformationLinkDataSourceGetInformationLinkDescriptor Method (Guid) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get an[InformationLinkDescriptor](T_Spotfire_Dxp_Data_Import_InformationLinkDescriptor.md)corresponding to given identifier.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)GetInformationLinkDescriptor Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)
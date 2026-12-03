# InformationLinkDataSourceFindAll Method

| InformationLinkDataSourceFindAll Method | Spotfire 15.1 API Reference |
| --- | --- |
Call this method with a search expression to get a collection of InformationLinkDescriptors matching the expression.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static InformationLinkDescriptorCollection FindAll( string searchExpression )
```

##### Parameters
searchExpressionType:SystemStringA search expression for matching metadata of InformationLinks

            in the form property:value (matching begining of words) or property::value (exact match)

            e.g. name::baseball.
##### Return Value
Type:[InformationLinkDescriptorCollection](T_Spotfire_Dxp_Data_Import_InformationLinkDescriptorCollection.md)Information link descriptors representing the elements matching the expression. If no match, the list is empty.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ImportException](T_Spotfire_Dxp_Data_Exceptions_ImportException.md) | If the application is offline, or if search fails due to some internal error. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)
# InformationLinkDataSourceFindAll Method

| InformationLinkDataSourceFindAll Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Call this method with a search expression to get a collection of InformationLinkDescriptors matching the expression.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)
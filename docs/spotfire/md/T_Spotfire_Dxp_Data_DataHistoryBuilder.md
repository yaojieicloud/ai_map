# DataHistoryBuilder Class

| DataHistoryBuilder Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a builder class to create detail information for the data history.
            The builder is used to add information to the data history for custom extensions such as[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md),[DataSource](T_Spotfire_Dxp_Data_DataSource.md),[Calculation](T_Spotfire_Dxp_Data_Calculation.md), and so forth.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataHistoryBuilderNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataHistoryBuilder
```

The DataHistoryBuilder type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddDetail](M_Spotfire_Dxp_Data_DataHistoryBuilder_AddDetail.md) | Adds detail information to the data history. |
|   | [AddDetailGroup](M_Spotfire_Dxp_Data_DataHistoryBuilder_AddDetailGroup.md) | Adds a detail group to the data history. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
The details can be added as a single information with the method[AddDetail(String)](M_Spotfire_Dxp_Data_DataHistoryBuilder_AddDetail.md)or add a group of informations using the method[AddDetailGroup(String)](M_Spotfire_Dxp_Data_DataHistoryBuilder_AddDetailGroup.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
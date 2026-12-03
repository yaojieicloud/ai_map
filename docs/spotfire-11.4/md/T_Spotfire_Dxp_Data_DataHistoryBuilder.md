# DataHistoryBuilder Class

| DataHistoryBuilder Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents a builder class to create detail information for the data history.
            The builder is used to add information to the data history for custom extensions such as[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md),[DataSource](T_Spotfire_Dxp_Data_DataSource.md),[Calculation](T_Spotfire_Dxp_Data_Calculation.md), and so forth.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataHistoryBuilderNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
The details can be added as a single information with the method[AddDetail(String)](M_Spotfire_Dxp_Data_DataHistoryBuilder_AddDetail.md)or add a group of informations using the method[AddDetailGroup(String)](M_Spotfire_Dxp_Data_DataHistoryBuilder_AddDetailGroup.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
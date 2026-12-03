# UnpivotTransformation Class

| UnpivotTransformation Class | Spotfire 15.1 API Reference |
| --- | --- |
Transforms short-wide data into tall-skinny data.

            Unpivot merges data from multiple value columns into one result column. 

            Data in identity columns is repeated for each value column and 

            the name of the value column is placed into a category column.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)Spotfire.Dxp.Data.TransformationsUnpivotTransformationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class UnpivotTransformation : DataTransformation
```

The UnpivotTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [UnpivotTransformation](M_Spotfire_Dxp_Data_Transformations_UnpivotTransformation__ctor.md) | Public constructor. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CategoryName](P_Spotfire_Dxp_Data_Transformations_UnpivotTransformation_CategoryName.md) | Name of the category column for merged column names. |
|   | [CategoryType](P_Spotfire_Dxp_Data_Transformations_UnpivotTransformation_CategoryType.md) | DataType of the category column. |
|   | [IdentityColumns](P_Spotfire_Dxp_Data_Transformations_UnpivotTransformation_IdentityColumns.md) | Identity columns are passed through and repeated for each unpivoted value. |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [RemoveNull](P_Spotfire_Dxp_Data_Transformations_UnpivotTransformation_RemoveNull.md) | Gets or sets whether null values shall be removed or not. |
|   | [ResultName](P_Spotfire_Dxp_Data_Transformations_UnpivotTransformation_ResultName.md) | Name of the result column holding the merged value column data. |
|   | [ResultType](P_Spotfire_Dxp_Data_Transformations_UnpivotTransformation_ResultType.md) | DataType of the result column. |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [ValueColumns](P_Spotfire_Dxp_Data_Transformations_UnpivotTransformation_ValueColumns.md) | Value column data is merged into one result column of data. Column names are merged into a category column. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Connect](M_Spotfire_Dxp_Data_DataTransformation_Connect.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_DataTransformation_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)
# DataFunctionTransformation Class

| DataFunctionTransformation Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a data transformation that uses an external function as a filter.

            The external function must take a single table as input and produce a single table as output.

            Metadata is not handled.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)Spotfire.Dxp.Data.TransformationsDataFunctionTransformationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class DataFunctionTransformation : DataTransformation
```

The DataFunctionTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataFunctionTransformation](M_Spotfire_Dxp_Data_Transformations_DataFunctionTransformation__ctor.md) | Initializes a new instance of the DataFunctionTransformation class. |
|   | [DataFunctionTransformation(DataFunctionDefinition)](M_Spotfire_Dxp_Data_Transformations_DataFunctionTransformation__ctor_1.md) | Initializes a new instance of the DataFunctionTransformation class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [FunctionDefinition](P_Spotfire_Dxp_Data_Transformations_DataFunctionTransformation_FunctionDefinition.md) | Gets the function definition used for the tranformation. |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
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
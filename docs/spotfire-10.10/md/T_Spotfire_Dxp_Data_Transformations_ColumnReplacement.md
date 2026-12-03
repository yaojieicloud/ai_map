# ColumnReplacement Class

| ColumnReplacement Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a replacement of one or several columns with a column formed from an expression in

            the expression transformation.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsColumnReplacementNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class ColumnReplacement : ISerializable
```

The ColumnReplacement type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnNameExpression](P_Spotfire_Dxp_Data_Transformations_ColumnReplacement_ColumnNameExpression.md) | The expression that defines the name of the column. |
|   | [ColumnSelection](P_Spotfire_Dxp_Data_Transformations_ColumnReplacement_ColumnSelection.md) | The columns that will be replaced by the calculated column. |
|   | [Expression](P_Spotfire_Dxp_Data_Transformations_ColumnReplacement_Expression.md) | The expression that defines the column. |
|   | [Formatter](P_Spotfire_Dxp_Data_Transformations_ColumnReplacement_Formatter.md) | The formatter that will be used for the column. If it is null, the default formatter for the data type of the result will be used. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Transformations_ColumnReplacement_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)
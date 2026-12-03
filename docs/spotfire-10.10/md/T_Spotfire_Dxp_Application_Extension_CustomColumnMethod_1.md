# CustomColumnMethodT Class

| CustomColumnMethodT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for custom data methods that operate on columns.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ComputationsDataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md)[Spotfire.Dxp.Data.ComputationsColumnMethod](T_Spotfire_Dxp_Data_Computations_ColumnMethod_1.md)TSpotfire.Dxp.Application.ExtensionCustomColumnMethodTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class CustomColumnMethod<T> : ColumnMethod<T>
```

##### Type Parameters
T
The CustomColumnMethodT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomColumnMethodT(String, String, DataType, String, String, String)](M_Spotfire_Dxp_Application_Extension_CustomColumnMethod_1__ctor.md) | Create a new column based method. |
|   | [CustomColumnMethodT(String, String, DataType, String, String, String, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomColumnMethod_1__ctor_1.md) | Create a new column based method. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MethodCategory](P_Spotfire_Dxp_Data_Computations_ColumnMethod_1_MethodCategory.md) | The data method category.(Inherited from[ColumnMethodT](T_Spotfire_Dxp_Data_Computations_ColumnMethod_1.md).) |
|   | [MethodNamespace](P_Spotfire_Dxp_Data_Computations_DataMethod_MethodNamespace.md) | Gets the namespace of the method. All method has to have a namespace.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
|   | [Name](P_Spotfire_Dxp_Data_Computations_DataMethod_Name.md) | Gets the name of the method as used in expressions.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CalculateColumnCore](M_Spotfire_Dxp_Data_Computations_ColumnMethod_1_CalculateColumnCore.md) | Calculates the column from the input column arguments by adding the row values to the column builder.(Inherited from[ColumnMethodT](T_Spotfire_Dxp_Data_Computations_ColumnMethod_1.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [SpecifyArgumentTypesCore](M_Spotfire_Dxp_Application_Extension_CustomColumnMethod_1_SpecifyArgumentTypesCore.md) | Override this method to specify the argument types. |
|   | [SpecifyColumnPropertiesUsedCore](M_Spotfire_Dxp_Application_Extension_CustomColumnMethod_1_SpecifyColumnPropertiesUsedCore.md) | Override this method to specify which column properties the custom method uses. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)
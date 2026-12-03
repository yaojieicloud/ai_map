# DataMethod Class

| DataMethod Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class is the base class for all calculation methods.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ComputationsDataMethod[Spotfire.Dxp.Data.ComputationsAggregationMethod](T_Spotfire_Dxp_Data_Computations_AggregationMethod.md)[Spotfire.Dxp.Data.ComputationsColumnMethodT](T_Spotfire_Dxp_Data_Computations_ColumnMethod_1.md)[Spotfire.Dxp.Data.ComputationsRowMethodT](T_Spotfire_Dxp_Data_Computations_RowMethod_1.md)Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class DataMethod
```

The DataMethod type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MethodCategory](P_Spotfire_Dxp_Data_Computations_DataMethod_MethodCategory.md) | Gets the data method category. |
|   | [MethodNamespace](P_Spotfire_Dxp_Data_Computations_DataMethod_MethodNamespace.md) | Gets the namespace of the method. All method has to have a namespace. |
|   | [Name](P_Spotfire_Dxp_Data_Computations_DataMethod_Name.md) | Gets the name of the method as used in expressions. |
|   | [RequiredLicense](P_Spotfire_Dxp_Data_Computations_DataMethod_RequiredLicense.md) | Gets the license that is needed for use of this data method. By default all methods have an AlwaysEnabled license. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
It is not possible to inherit from this class directly.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)
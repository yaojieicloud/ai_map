# RowMethodT Class

| RowMethodT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for calculation methods which operates on rows.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ComputationsDataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md)Spotfire.Dxp.Data.ComputationsRowMethodT[Spotfire.Dxp.Application.ExtensionCustomRowMethodT](T_Spotfire_Dxp_Application_Extension_CustomRowMethod_1.md)Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class RowMethod<T> : DataMethod, IPublicMethod
```

##### Type Parameters
TThe type of the result.
The RowMethodT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Data_Computations_RowMethod_1_Description.md) | Gets a description of what the method does. This is shown in the user interface to describe to the user how to use the method. |
|   | [DisplayName](P_Spotfire_Dxp_Data_Computations_RowMethod_1_DisplayName.md) | Gets the display name for the method name. This is not the name used in expressions but the name shown in the UI. |
|   | [MethodCategory](P_Spotfire_Dxp_Data_Computations_RowMethod_1_MethodCategory.md) | Gets the data method category.(Overrides[DataMethodMethodCategory](P_Spotfire_Dxp_Data_Computations_DataMethod_MethodCategory.md).) |
|   | [MethodNamespace](P_Spotfire_Dxp_Data_Computations_DataMethod_MethodNamespace.md) | Gets the namespace of the method. All method has to have a namespace.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
|   | [Name](P_Spotfire_Dxp_Data_Computations_DataMethod_Name.md) | Gets the name of the method as used in expressions.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
|   | [RequiredLicense](P_Spotfire_Dxp_Data_Computations_DataMethod_RequiredLicense.md) | Gets the license that is needed for use of this data method. By default all methods have an AlwaysEnabled license.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
|   | [Section](P_Spotfire_Dxp_Data_Computations_RowMethod_1_Section.md) | Gets which section should the method be part of, see the Sections class for predefined sections. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CalculateRowValueCore](M_Spotfire_Dxp_Data_Computations_RowMethod_1_CalculateRowValueCore.md) | Calculates the value for a row. The method should modify the resultDataValue with the result of the calculation. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
This class cannot be inherited from, see the CustomRowMethod<T> class for

            creating custom row methods.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)
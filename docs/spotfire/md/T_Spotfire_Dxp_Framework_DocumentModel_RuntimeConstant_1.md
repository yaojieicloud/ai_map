# RuntimeConstantT Class

| RuntimeConstantT Class | Spotfire 15.1 API Reference |
| --- | --- |
Holds a constant value that is lazily computed when first

            accessed. If the value implements IDisposable, it is disposed when the 

            owning[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)is detached.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelRuntimeConstantTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ImmutableAttribute] public sealed class RuntimeConstant<T>
```

##### Type Parameters
T
The RuntimeConstantT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Value](P_Spotfire_Dxp_Framework_DocumentModel_RuntimeConstant_1_Value.md) | Gets the value. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)
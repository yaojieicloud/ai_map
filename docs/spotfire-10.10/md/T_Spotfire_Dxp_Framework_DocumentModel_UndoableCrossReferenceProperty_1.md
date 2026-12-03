# UndoableCrossReferencePropertyT Class

| UndoableCrossReferencePropertyT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Manages a property that does not own its value. Assignments to the property will be 

            recorded as undoable commands.
## Inheritance Hierarchy

---
SystemObjectNodeUndoableNodeBaseUndoableNodeUndoablePropertyNodeSpotfire.Dxp.Framework.DocumentModelUndoableCrossReferencePropertyTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] public class UndoableCrossReferenceProperty<T> : UndoablePropertyNode where T : DocumentNode
```

##### Type Parameters
TThe type of the[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)pointed to by this UndoableCrossReferenceProperty.
The UndoableCrossReferencePropertyT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Value](P_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1_Value.md) | Gets or sets the value of the managed node. Assignment of objects with the same value as the current value, will be ignored. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1_GetObjectData.md) | Implements ISerializable.(OverridesUndoablePropertyNode.GetObjectData(SerializationInfo, StreamingContext).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
The value of an UndoableCrossReferenceProperty must be a class deriving from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)ornull. An UndoableCrossReferenceProperty does not

            own its value, it only points to a[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)that is owned 

            somewhere else in the document. Thus the value of an UndoableCrossReferenceProperty 

            is not part sub tree in which the UndoableCrossReferenceProperty lives.
When the DocumentNode pointed to by an UndoableCrossReferenceProperty is detached, the value of the UndoableCrossReferenceProperty is set to null by the document model framework. This action is undoable and generates an event.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)
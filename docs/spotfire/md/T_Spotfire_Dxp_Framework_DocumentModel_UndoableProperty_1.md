# UndoablePropertyT Class

| UndoablePropertyT Class | Spotfire 15.1 API Reference |
| --- | --- |
Manages a property that owns its value and 

            where assignments to the property will be 

            recorded as undoable commands.
## Inheritance Hierarchy

---
SystemObjectNodeUndoableNodeBaseUndoableNodeUndoablePropertyNodeSpotfire.Dxp.Framework.DocumentModelUndoablePropertyTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] public sealed class UndoableProperty<T> : UndoablePropertyNode
```

##### Type Parameters
TThe type of the managed property.
The UndoablePropertyT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Value](P_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1_Value.md) | Gets or sets the value of this UndoablePropertyT. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
The UndoableProperty class can be used 

            for classes deriving from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)and basic values like strings and ints etc.

            A[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)held by an UndoableProperty is owned and thus part of the 

            sub tree in which the UndoableProperty lives.
The content type for the property must be serializable. If this is not the case an InvalidOperationException will be thrown when an instance of the UndoablePropertyT is created.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)
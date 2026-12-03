# Trigger Class

| Trigger Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The abstract base class for triggers.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelTriggerNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract class Trigger
```

The Trigger type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCompositeTrigger](M_Spotfire_Dxp_Framework_DocumentModel_Trigger_CreateCompositeTrigger.md) | Creates a Trigger that fires when any of the specified triggers fire. |
|   | [CreateMutablePropertyTriggerT(DocumentNode, PropertyName, PropertyName)](M_Spotfire_Dxp_Framework_DocumentModel_Trigger_CreateMutablePropertyTrigger__1.md) | Creates a Trigger that fires and dynamically re-computes a nested Trigger when the contents of an UndoablePropertyT or UndoableCrossReferencePropertyT changes. |
|   | [CreateMutablePropertyTriggerT(DocumentNode, PropertyName, ReferenceTriggerDeclarerT)](M_Spotfire_Dxp_Framework_DocumentModel_Trigger_CreateMutablePropertyTrigger__1_1.md) | Creates a Trigger that fires and dynamically re-computes a nested Trigger when the contents of an UndoablePropertyT or UndoableCrossReferencePropertyT changes. |
|   | [CreatePropertyTrigger](M_Spotfire_Dxp_Framework_DocumentModel_Trigger_CreatePropertyTrigger.md) | Creates a Trigger that fires when one of the specified properties on the specified node are changed. |
|   | [CreateSubTreeTrigger](M_Spotfire_Dxp_Framework_DocumentModel_Trigger_CreateSubTreeTrigger.md) | Creates a Trigger that fires when certain changes in a sub-tree are made. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md) | A trigger that never fires. |
Top
## Remarks

---
Triggers are used to define when

            a[RuntimePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1.md)shall be invalidated and when internal and 

            external events are raised.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)[Spotfire.Dxp.Framework.DocumentModelRuntimePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1.md)[Spotfire.Dxp.Framework.DocumentModelExternalEventManager](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md)[DocumentNodeDeclareInternalEventHandlers(InternalEventManager)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeclareInternalEventHandlers.md)
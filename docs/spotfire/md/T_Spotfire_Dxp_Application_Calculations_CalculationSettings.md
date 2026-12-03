# CalculationSettings Class

| CalculationSettings Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for calculation settings. Holds the input to a calculation and uses it to determine when the calculation needs to be rerun, 

            invalidated etc. This class must be extended to implement a specialized settings class that is suited for a concrete calculations implementation.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.CalculationsCalculationSettings[Spotfire.Dxp.Application.Calculations.DataRelationshipsDataRelationshipsCalculationSettings](T_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationSettings.md)Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public abstract class CalculationSettings : DocumentNode
```

The CalculationSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CalculationSettings](M_Spotfire_Dxp_Application_Calculations_CalculationSettings__ctor.md) | Creates a CalculationSettings object. |
|   | [CalculationSettings(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Application_Calculations_CalculationSettings__ctor_1.md) | Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsNew](P_Spotfire_Dxp_Application_Calculations_CalculationSettings_IsNew.md) | Gets whether or not a settings object is new, that is, is associated with a calculation instance that has not been executed yet. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [UpdateBehavior](P_Spotfire_Dxp_Application_Calculations_CalculationSettings_UpdateBehavior.md) | Gets the update behavior of the calculation. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddDependency(CalculationDependencyIdentifier, DataColumn)](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_AddDependency.md) | Creates a dependency on a DataColumn identified by identifier. If a dependency with that identifier already exists it will replace the old dependency with the new one. |
|   | [AddDependency(CalculationDependencyIdentifier, DataSelection)](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_AddDependency_1.md) | Creates a dependency on a dataselection identified by identifier. If a dependency with that identifier already exists it will replace the old dependency with the new one. |
|   | [AddDependency(CalculationDependencyIdentifier, IEnumerableDataColumn)](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_AddDependency_2.md) | Creates a dependency on a number of DataColumn objects identified by identifier. If a dependency with that identifier already exists it will replace the old dependency with the new one. |
|   | [CreateEventRelay(PropertyName, StatelessDependencyDeclarer)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateEventRelay.md) | Creates an event relay. An event relay is a property in the document model which propagates event. An event is raised for the event relay whenever when the trigger returned by the specified dependencyDeclarer fires.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateEventRelay(PropertyName, StatelessDependencyDeclarer, EventRelayMode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateEventRelay_1.md) | Creates an event relay. An event relay is a property in the document model which propagates event. An event is raised for the event relay whenever when the trigger returned by the specified dependencyDeclarer fires.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyT(PropertyName, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_1.md) | Creates an UndoableListT and assigns it to the specified field. The UndoableListT will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyT(PropertyName, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_3.md) | Creates an UndoableSetT and assigns it to the specified field. The UndoableSetT will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTNode(PropertyName, UndoableCrossReferencePropertyTNode, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1.md) | Creates an UndoableCrossReferencePropertyT and assigns it to the specified field. The UndoableCrossReferencePropertyT will have the specified propertyName and initialValue.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyT(PropertyName, UndoablePropertyT, T)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_2.md) | Creates an UndoablePropertyT and assigns it to the specified field. The UndoablePropertyT will have the specified propertyName and initialValue.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTKey, TValue(PropertyName, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__2_1.md) | Creates an UndoableDictionaryTKey, TValue and assigns it to the specified field. The UndoableDictionaryTKey, TValue will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTKey, TNode(PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__2.md) | Creates an UndoableKeyedCollectionTKey, TNode and assigns it to the specified field. The UndoableKeyedCollectionTKey, TNode will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateReadOnlyProperty__1.md) | Creates a read-only property of type T and assigns it to the specified field.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateRuntimeConstantT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateRuntimeConstant__1.md) | Creates a runtime constant. A runtime constant is a property in the document model whose value is computed once when first accessed. The value is then disposed along with the DocumentNode.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateRuntimePropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateRuntimeProperty__1.md) | Creates a RuntimePropertyT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeclareInternalEventHandlers](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_DeclareInternalEventHandlers.md) | Override this method to declare handlers of internal events.(Overrides[DocumentNodeDeclareInternalEventHandlers(InternalEventManager)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeclareInternalEventHandlers.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1.md) | Deserializes an UndoableCrossReferencePropertyT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_1.md) | Deserializes an UndoableListT with value of type T stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_2.md) | Deserializes an UndoablePropertyT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_3.md) | Deserializes an UndoableSetT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyTKey, TValue(SerializationInfo, StreamingContext, PropertyName, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__2_1.md) | Deserializes an UndoableDictionaryTKey, TValue stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyTKey, TNode(SerializationInfo, StreamingContext, PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__2.md) | Deserializes an UndoableKeyedCollectionTKey, TNode stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeReadOnlyProperty__1.md) | Deserializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DuplicateSubtreeT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DuplicateSubtree__1.md) | Returns a copy of the sub tree spanned from this node that has the same outwards non-owning references. The returned copy will be in state New and is intended to be attached to the document immediately.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetAdditionalIsValidTriggers](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_GetAdditionalIsValidTriggers.md) | If a subclass has additional dependencies besides those added to the baseclass this method can be overridden to indicate when the input to the calculation has changed/disappeared so the calculation can no longer produce a sensible result. This will trigger the Calculation.HasValidValue property and cause invalid columns to be output the next time the calculation is run. |
|   | [GetAdditionalNeedsRefreshTriggers](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_GetAdditionalNeedsRefreshTriggers.md) | If a subclass has additional dependencies besides those added to the baseclass this method can be overridden to indicate when the input to the calculation has changed to warrant an invalidation or recalculation depending on UpdateBehavior. This will trigger the Calculation.NeedsRefresh property. |
|   | [GetColumnDependencies](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_GetColumnDependencies.md) | Get the column dependencies identified by a given CalculationDependencyIdentifier |
|   | [GetDataSelectionDependency](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_GetDataSelectionDependency.md) | Get the DataSelection dependency identified by a given CalculationDependencyIdentifier |
|   | [GetObjectData](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Overrides[DocumentNodeGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetObjectData.md).) |
|   | [GetPersistedTypeName](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedTypeName.md) | Can be used in the deserialization constructor to get the type name that the class corresponding to this class had when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPersistedVersion](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedVersion.md) | Can be used in the deserialization constructor to get the persistence version that this class was marked with when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetSelectedRows](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_GetSelectedRows.md) | Obsolete.Gets the selected rows for a datatable and a CalculationDependencyIdentifier that has been registered together with a DataSelection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [GetUpdateBehaviorTriggerCore](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_GetUpdateBehaviorTriggerCore.md) | Override this method to provide a trigger which fire when the value of the UpdateBehavior changes. |
|   | [InternalTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_InternalTransaction.md) | Starts an internal transaction on the document model by executing the specified executor delegate.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnConfigure](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_OnConfigure.md) | Allows a node to configure itself to the surrounding document.(Overrides[DocumentNodeOnConfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigure.md).) |
|   | [OnConfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigured.md) | Allows a node to configure itself to the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigure.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigured.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1.md) | Serializes an Undoable*Property with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_1.md) | Serializes an UndoableList with values of type T storing it in info with key list.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_2.md) | Serializes an UndoableProperty with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_3.md) | Serializes an UndoableSet storing it in info with key given by the property name of the set.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TValue(SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2.md) | Serializes an UndoableDictionary storing it in info with key given by the property name of the dictionary.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TNode(SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2_1.md) | Serializes an UndoableKeyedCollectionTKey, TNode storing it in info with key given by the property name of the keyedCollection.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeReadOnlyProperty__1.md) | Serializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [ValidateAttached](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ValidateAttached.md) | Validates that the node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ValidateSettings](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_ValidateSettings.md) | Validates the suggested columns, filtering selections and marking selections with respect to the current Settings and Results. In particular this means checking for circular references. This method is meant to be called from a dialog before allowing the user to set up dependencies that would cause errors. If the implementer forgets to do this the framework will run the same check before trying to calculate but without any chance for the user to modify their choices. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Remarks

---
Adding the input as dependencies allows the framework to ask for a recalculation/invalidation when they change. In addition it will 

            detect when they disappear due to the user deleting vital columns and avoid recalculation until new ones are set up. The deriving class can ask 

            this base class for default result types such as columns or tables by using[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)objects created in the nested[CalculationSettingsCalculationDependencyIdentifiers](T_Spotfire_Dxp_Application_Calculations_CalculationSettings_CalculationDependencyIdentifiers.md)class. These should then be

            exposed as normal properties in the deriving class so user of the implementation calculation doesn't have to know anything about identifiers etc.
## Examples

---
This example show a sample implementation of this class.
```csharp
internal class MyCalculationSettings : CalculationSettings { #region Classes for property names public new abstract class PropertyNames : CalculationSettings.PropertyNames { // empty } #endregion // Classes for property names #region Classes for calculation dependency identifiers public new abstract class CalculationDependencyIdentifiers : CalculationSettings.CalculationDependencyIdentifiers { internal static readonly CalculationDependencyIdentifier XColumns = CreateIdentifier("XColumns"); internal static readonly CalculationDependencyIdentifier YColumns = CreateIdentifier("YColumns"); internal static readonly CalculationDependencyIdentifier DataFilteringSelection = CreateIdentifier("DataFilteringSelection"); } #endregion #region Properties public override CalculationUpdateBehavior UpdateBehavior { get { return CalculationUpdateBehavior.Invalidate; } } public DataTable XColumnsSourceDataTable { get { DataColumnCalculationDependencyCollection dep = GetColumnDependencies(CalculationDependencyIdentifiers.XColumns); if (dep != null) { // unlike asking the columns for their ancestor table this will always work even if the user has deleted all columns // in the table and is thus preferable return dep.DataTable; } return null; } } public IEnumerable<DataColumn> XColumns { get { DataColumnCalculationDependencyCollection dep = GetColumnDependencies(CalculationDependencyIdentifiers.XColumns); if (dep != null) { return dep.Columns; } return new List<DataColumn>(); } set { AddDependency(CalculationDependencyIdentifiers.XColumns, value); } } public IEnumerable<DataColumn> YColumns { get { DataColumnCalculationDependencyCollection dep = GetColumnDependencies(CalculationDependencyIdentifiers.YColumns); if (dep != null) { return dep.Columns; } return new List<DataColumn>(); } set { AddDependency(CalculationDependencyIdentifiers.YColumns, value); } } // the steps for a dependency on marking are exactly the same public DataFilteringSelection DataFilteringSelection { get { DataSelectionCalculationDependency dep = GetDataSelectionDependency(CalculationDependencyIdentifiers.DataFilteringSelection); if(dep!=null) { return dep.DataSelection; } return null; } set { AddDependency(CalculationDependencyIdentifiers.DataFilteringSelection, value); } } #endregion #region Construction public MyCalculationSettings() { } #endregion #region ISerializable Members protected MyCalculationSettings(SerializationInfo info, StreamingContext context) : base(info, context) { } protected override void GetObjectData(SerializationInfo info, StreamingContext context) { base.GetObjectData(info, context); } #endregion }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)[Spotfire.Dxp.Application.ExtensionCustomCalculationTSettings, TResults](T_Spotfire_Dxp_Application_Extension_CustomCalculation_2.md)[Spotfire.Dxp.Application.CalculationsCalculationResults](T_Spotfire_Dxp_Application_Calculations_CalculationResults.md)
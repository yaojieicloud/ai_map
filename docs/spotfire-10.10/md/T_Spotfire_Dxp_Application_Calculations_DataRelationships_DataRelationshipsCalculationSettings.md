# DataRelationshipsCalculationSettings Class

| DataRelationshipsCalculationSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Defines the input to a[DataRelationshipsCalculation](T_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculation.md)
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.CalculationsCalculationSettings](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)Spotfire.Dxp.Application.Calculations.DataRelationshipsDataRelationshipsCalculationSettingsNamespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class DataRelationshipsCalculationSettings : CalculationSettings
```

The DataRelationshipsCalculationSettings type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ComparisonMethod](P_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationSettings_ComparisonMethod.md) | Gets or sets the ComparisonMethod of the data relationships calculation. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataFilteringSelectionReference](P_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationSettings_DataFilteringSelectionReference.md) | Specifies which DataFilteringSelection the DataRelationshipsCalculation operates on. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsNew](P_Spotfire_Dxp_Application_Calculations_CalculationSettings_IsNew.md) | Gets whether or not a settings object is new, that is, is associated with a calculation instance that has not been executed yet.(Inherited from[CalculationSettings](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [XColumns](P_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationSettings_XColumns.md) | Represents one of the column sets to compare. |
|   | [YColumns](P_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationSettings_YColumns.md) | Represents one of the column sets to compare. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyPreferences](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationSettings_ApplyPreferences.md) | Initializes the settings with the preferences of the current user. Preferences consists of the two column sets, the comparison method and table name to operate on. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SavePreferences](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationSettings_SavePreferences.md) | Saves the user preferences to match the current settings. Preferences consists of the two column sets, the comparison method and table name to operate on. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [ValidateSettings](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_ValidateSettings.md) | Validates the suggested columns, filtering selections and marking selections with respect to the current Settings and Results. In particular this means checking for circular references. This method is meant to be called from a dialog before allowing the user to set up dependencies that would cause errors. If the implementer forgets to do this the framework will run the same check before trying to calculate but without any chance for the user to modify their choices.(Inherited from[CalculationSettings](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md).) |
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
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)
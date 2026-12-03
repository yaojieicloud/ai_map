# DataRelationshipsCalculation Class

| DataRelationshipsCalculation Class | Spotfire 15.1 API Reference |
| --- | --- |
Given two sets of columns, an active filtering and a statistical method outputs a data table

            with correlations between the columns.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.DataCalculation](T_Spotfire_Dxp_Data_Calculation.md)[Spotfire.Dxp.Application.CalculationsCalculation](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md)[DataRelationshipsCalculationSettings](T_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationSettings.md),[DataRelationshipsCalculationResults](T_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationResults.md)Spotfire.Dxp.Application.Calculations.DataRelationshipsDataRelationshipsCalculationNamespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class DataRelationshipsCalculation : Calculation<DataRelationshipsCalculationSettings, DataRelationshipsCalculationResults>
```

The DataRelationshipsCalculation type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CalculationResults](P_Spotfire_Dxp_Application_Calculations_Calculation_2_CalculationResults.md) | Gets the CalculationResults implementation associated with this calculation.(Inherited from[CalculationTSettings, TResults](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md).) |
|   | [CalculationSettings](P_Spotfire_Dxp_Application_Calculations_Calculation_2_CalculationSettings.md) | Gets the CalculationSettings associated with this calculation.(Inherited from[CalculationTSettings, TResults](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsValid](P_Spotfire_Dxp_Data_Calculation_IsValid.md) | Gets a value indicating whether or not this calculation can be calculated. A calculation may for example be invalid when vital dependencies are missing.(Inherited from[Calculation](T_Spotfire_Dxp_Data_Calculation.md).) |
|   | [Name](P_Spotfire_Dxp_Application_Calculations_Calculation_2_Name.md) | Gets the unique name of this calculation instance.(Inherited from[CalculationTSettings, TResults](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md).) |
|   | [NeedsRefresh](P_Spotfire_Dxp_Data_Calculation_NeedsRefresh.md) | Gets a value indicating whether or not this calculation needs refreshing (through a call to Execute) to make sure that its results are up-to-date.(Inherited from[Calculation](T_Spotfire_Dxp_Data_Calculation.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Data_Calculation_TypeId.md) | Gets the type identifier for the Calculation.(Inherited from[Calculation](T_Spotfire_Dxp_Data_Calculation.md).) |
|   | [UpdateBehavior](P_Spotfire_Dxp_Data_Calculation_UpdateBehavior.md) | Gets the CalculationUpdateBehavior of the calculation.(Inherited from[Calculation](T_Spotfire_Dxp_Data_Calculation.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Execute](M_Spotfire_Dxp_Application_Calculations_Calculation_2_Execute.md) | Execute the calculation. If the results exists they will updated - otherwise they will be created.(Inherited from[CalculationTSettings, TResults](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md).) |
|   | [Execute(CalculationExecutionPromptMode)](M_Spotfire_Dxp_Application_Calculations_Calculation_2_Execute_1.md) | Execute the calculation. If the results exists they will updated - otherwise they will be created.(Inherited from[CalculationTSettings, TResults](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SetName](M_Spotfire_Dxp_Application_Calculations_Calculation_2_SetName.md) | Set the unique (within the CalculationCollection) name of this Calculation instance.(Inherited from[CalculationTSettings, TResults](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md).) |
|   | [ToString](M_Spotfire_Dxp_Data_Calculation_ToString.md) | Returns a String that represents this instance.(Inherited from[Calculation](T_Spotfire_Dxp_Data_Calculation.md).) |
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
Calculates statistical correlations between[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)s using one of the methods given in[ComparisonMethod](T_Spotfire_Dxp_Application_Calculations_DataRelationships_ComparisonMethod.md), and outputs the results to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)